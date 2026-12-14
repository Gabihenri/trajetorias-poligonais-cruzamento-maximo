-- Aplica ambientes LaTeX apenas à versão PDF, sem alterar o HTML.
local targets = {
  ["thm-main"] = "theorem",
  ["lem-upper"] = "lemma",
  ["lem-tangents"] = "lemma"
}

function Pandoc(doc)
  local source = doc.blocks
  local result = pandoc.List()
  local i = 1

  while i <= #source do
    local block = source[i]
    local env = nil
    local heading_level = nil

    if block.t == "Header" then
      env = targets[block.identifier]
      heading_level = block.level
    end

    if env == nil then
      result:insert(block)
      i = i + 1
    else
      result:insert(block)
      result:insert(pandoc.RawBlock("latex", "\\begin{" .. env .. "}"))
      i = i + 1

      while i <= #source do
        local current = source[i]

        -- O enunciado do teorema termina após a lista de conclusões.
        if env == "theorem" and current.t == "BulletList" then
          result:insert(current)
          i = i + 1
          break
        end

        -- Lemas terminam antes do próximo cabeçalho do mesmo nível;
        -- todos os ambientes terminam antes de uma régua divisória.
        if current.t == "HorizontalRule" then
          break
        end
        if current.t == "Header" and current.level <= heading_level then
          break
        end

        result:insert(current)
        i = i + 1
      end

      result:insert(pandoc.RawBlock("latex", "\\end{" .. env .. "}"))
    end
  end

  return pandoc.Pandoc(result, doc.meta)
end
