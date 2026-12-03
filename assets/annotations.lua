local commands = {
  ["key-point"] = "PdfKeyPoint",
  ["pending-review"] = "PdfPendingReview",
}

function Span(span)
  local command
  for _, class in ipairs(span.classes) do
    if commands[class] then
      if command and command ~= commands[class] then
        error("Use only one of .key-point and .pending-review per span.")
      end
      command = commands[class]
    end
  end

  if command then
    return {
      pandoc.RawInline("latex", "\\" .. command .. "{"),
      span,
      pandoc.RawInline("latex", "}"),
    }
  end
end
