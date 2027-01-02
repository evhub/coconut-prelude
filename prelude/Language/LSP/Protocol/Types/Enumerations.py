#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28760b2f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Language/LSP/Protocol/Types/Enumerations.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Protocol.Types.Enumerations: the protocol's enumerations (made from the protocol's own description, version 3.17.0).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



from enum import Enum  #5 (line in Coconut source)


class CodeActionKind(str, Enum):  #8 (line in Coconut source)
    """A set of predefined code action kinds."""  #9 (line in Coconut source)
    Empty = ""  #10 (line in Coconut source)
    QuickFix = "quickfix"  #11 (line in Coconut source)
    Refactor = "refactor"  #12 (line in Coconut source)
    RefactorExtract = "refactor.extract"  #13 (line in Coconut source)
    RefactorInline = "refactor.inline"  #14 (line in Coconut source)
    RefactorMove = "refactor.move"  #15 (line in Coconut source)
    RefactorRewrite = "refactor.rewrite"  #16 (line in Coconut source)
    Source = "source"  #17 (line in Coconut source)
    SourceOrganizeImports = "source.organizeImports"  #18 (line in Coconut source)
    SourceFixAll = "source.fixAll"  #19 (line in Coconut source)
    Notebook = "notebook"  #20 (line in Coconut source)


class CodeActionTriggerKind(int, Enum):  #23 (line in Coconut source)
    """The reason why code actions were requested."""  #24 (line in Coconut source)
    Invoked = 1  #25 (line in Coconut source)
    Automatic = 2  #26 (line in Coconut source)


class CompletionItemKind(int, Enum):  #29 (line in Coconut source)
    """The kind of a completion entry."""  #30 (line in Coconut source)
    Text = 1  #31 (line in Coconut source)
    Method = 2  #32 (line in Coconut source)
    Function = 3  #33 (line in Coconut source)
    Constructor = 4  #34 (line in Coconut source)
    Field = 5  #35 (line in Coconut source)
    Variable = 6  #36 (line in Coconut source)
    Class = 7  #37 (line in Coconut source)
    Interface = 8  #38 (line in Coconut source)
    Module = 9  #39 (line in Coconut source)
    Property = 10  #40 (line in Coconut source)
    Unit = 11  #41 (line in Coconut source)
    Value = 12  #42 (line in Coconut source)
    Enum = 13  #43 (line in Coconut source)
    Keyword = 14  #44 (line in Coconut source)
    Snippet = 15  #45 (line in Coconut source)
    Color = 16  #46 (line in Coconut source)
    File = 17  #47 (line in Coconut source)
    Reference = 18  #48 (line in Coconut source)
    Folder = 19  #49 (line in Coconut source)
    EnumMember = 20  #50 (line in Coconut source)
    Constant = 21  #51 (line in Coconut source)
    Struct = 22  #52 (line in Coconut source)
    Event = 23  #53 (line in Coconut source)
    Operator = 24  #54 (line in Coconut source)
    TypeParameter = 25  #55 (line in Coconut source)


class CompletionItemTag(int, Enum):  #58 (line in Coconut source)
    """
    Completion item tags are extra annotations that tweak the rendering of a completion
    item.
    """  #62 (line in Coconut source)
    Deprecated = 1  #63 (line in Coconut source)


class CompletionTriggerKind(int, Enum):  #66 (line in Coconut source)
    """How a completion was triggered."""  #67 (line in Coconut source)
    Invoked = 1  #68 (line in Coconut source)
    TriggerCharacter = 2  #69 (line in Coconut source)
    TriggerForIncompleteCompletions = 3  #70 (line in Coconut source)


class DiagnosticSeverity(int, Enum):  #73 (line in Coconut source)
    """The diagnostic's severity."""  #74 (line in Coconut source)
    Error = 1  #75 (line in Coconut source)
    Warning = 2  #76 (line in Coconut source)
    Information = 3  #77 (line in Coconut source)
    Hint = 4  #78 (line in Coconut source)


class DiagnosticTag(int, Enum):  #81 (line in Coconut source)
    """The diagnostic tags."""  #82 (line in Coconut source)
    Unnecessary = 1  #83 (line in Coconut source)
    Deprecated = 2  #84 (line in Coconut source)


class DocumentDiagnosticReportKind(str, Enum):  #87 (line in Coconut source)
    """The document diagnostic report kinds."""  #88 (line in Coconut source)
    Full = "full"  #89 (line in Coconut source)
    Unchanged = "unchanged"  #90 (line in Coconut source)


class DocumentHighlightKind(int, Enum):  #93 (line in Coconut source)
    """A document highlight kind."""  #94 (line in Coconut source)
    Text = 1  #95 (line in Coconut source)
    Read = 2  #96 (line in Coconut source)
    Write = 3  #97 (line in Coconut source)


class ErrorCodes(int, Enum):  #100 (line in Coconut source)
    """Predefined error codes."""  #101 (line in Coconut source)
    ParseError = -32700  #102 (line in Coconut source)
    InvalidRequest = -32600  #103 (line in Coconut source)
    MethodNotFound = -32601  #104 (line in Coconut source)
    InvalidParams = -32602  #105 (line in Coconut source)
    InternalError = -32603  #106 (line in Coconut source)
    ServerNotInitialized = -32002  #107 (line in Coconut source)
    UnknownErrorCode = -32001  #108 (line in Coconut source)


class FailureHandlingKind(str, Enum):  #111 (line in Coconut source)
    Abort = "abort"  #112 (line in Coconut source)
    Transactional = "transactional"  #113 (line in Coconut source)
    TextOnlyTransactional = "textOnlyTransactional"  #114 (line in Coconut source)
    Undo = "undo"  #115 (line in Coconut source)


class FileChangeType(int, Enum):  #118 (line in Coconut source)
    """The file event type."""  #119 (line in Coconut source)
    Created = 1  #120 (line in Coconut source)
    Changed = 2  #121 (line in Coconut source)
    Deleted = 3  #122 (line in Coconut source)


class FileOperationPatternKind(str, Enum):  #125 (line in Coconut source)
    """A pattern kind describing if a glob pattern matches a file a folder or both."""  #126 (line in Coconut source)
    File = "file"  #127 (line in Coconut source)
    Folder = "folder"  #128 (line in Coconut source)


class FoldingRangeKind(str, Enum):  #131 (line in Coconut source)
    """A set of predefined range kinds."""  #132 (line in Coconut source)
    Comment = "comment"  #133 (line in Coconut source)
    Imports = "imports"  #134 (line in Coconut source)
    Region = "region"  #135 (line in Coconut source)


class InlayHintKind(int, Enum):  #138 (line in Coconut source)
    """Inlay hint kinds."""  #139 (line in Coconut source)
    Type = 1  #140 (line in Coconut source)
    Parameter = 2  #141 (line in Coconut source)


class InlineCompletionTriggerKind(int, Enum):  #144 (line in Coconut source)
    """Describes how an InlineCompletionItemProvider was triggered."""  #145 (line in Coconut source)
    Invoked = 1  #146 (line in Coconut source)
    Automatic = 2  #147 (line in Coconut source)


class InsertTextFormat(int, Enum):  #150 (line in Coconut source)
    """
    Defines whether the insert text in a completion item should be interpreted as plain
    text or a snippet.
    """  #154 (line in Coconut source)
    PlainText = 1  #155 (line in Coconut source)
    Snippet = 2  #156 (line in Coconut source)


class InsertTextMode(int, Enum):  #159 (line in Coconut source)
    """How whitespace and indentation is handled during completion item insertion."""  #160 (line in Coconut source)
    AsIs = 1  #161 (line in Coconut source)
    AdjustIndentation = 2  #162 (line in Coconut source)


class LSPErrorCodes(int, Enum):  #165 (line in Coconut source)
    RequestFailed = -32803  #166 (line in Coconut source)
    ServerCancelled = -32802  #167 (line in Coconut source)
    ContentModified = -32801  #168 (line in Coconut source)
    RequestCancelled = -32800  #169 (line in Coconut source)


class LanguageKind(str, Enum):  #172 (line in Coconut source)
    """Predefined Language kinds."""  #173 (line in Coconut source)
    ABAP = "abap"  #174 (line in Coconut source)
    WindowsBat = "bat"  #175 (line in Coconut source)
    BibTeX = "bibtex"  #176 (line in Coconut source)
    Clojure = "clojure"  #177 (line in Coconut source)
    Coffeescript = "coffeescript"  #178 (line in Coconut source)
    C = "c"  #179 (line in Coconut source)
    CPP = "cpp"  #180 (line in Coconut source)
    CSharp = "csharp"  #181 (line in Coconut source)
    CSS = "css"  #182 (line in Coconut source)
    D = "d"  #183 (line in Coconut source)
    Delphi = "pascal"  #184 (line in Coconut source)
    Diff = "diff"  #185 (line in Coconut source)
    Dart = "dart"  #186 (line in Coconut source)
    Dockerfile = "dockerfile"  #187 (line in Coconut source)
    Elixir = "elixir"  #188 (line in Coconut source)
    Erlang = "erlang"  #189 (line in Coconut source)
    FSharp = "fsharp"  #190 (line in Coconut source)
    GitCommit = "git-commit"  #191 (line in Coconut source)
    GitRebase = "rebase"  #192 (line in Coconut source)
    Go = "go"  #193 (line in Coconut source)
    Groovy = "groovy"  #194 (line in Coconut source)
    Handlebars = "handlebars"  #195 (line in Coconut source)
    Haskell = "haskell"  #196 (line in Coconut source)
    HTML = "html"  #197 (line in Coconut source)
    Ini = "ini"  #198 (line in Coconut source)
    Java = "java"  #199 (line in Coconut source)
    JavaScript = "javascript"  #200 (line in Coconut source)
    JavaScriptReact = "javascriptreact"  #201 (line in Coconut source)
    JSON = "json"  #202 (line in Coconut source)
    LaTeX = "latex"  #203 (line in Coconut source)
    Less = "less"  #204 (line in Coconut source)
    Lua = "lua"  #205 (line in Coconut source)
    Makefile = "makefile"  #206 (line in Coconut source)
    Markdown = "markdown"  #207 (line in Coconut source)
    ObjectiveC = "objective-c"  #208 (line in Coconut source)
    ObjectiveCPP = "objective-cpp"  #209 (line in Coconut source)
    Pascal = "pascal"  #210 (line in Coconut source)
    Perl = "perl"  #211 (line in Coconut source)
    Perl6 = "perl6"  #212 (line in Coconut source)
    PHP = "php"  #213 (line in Coconut source)
    Powershell = "powershell"  #214 (line in Coconut source)
    Pug = "jade"  #215 (line in Coconut source)
    Python = "python"  #216 (line in Coconut source)
    R = "r"  #217 (line in Coconut source)
    Razor = "razor"  #218 (line in Coconut source)
    Ruby = "ruby"  #219 (line in Coconut source)
    Rust = "rust"  #220 (line in Coconut source)
    SCSS = "scss"  #221 (line in Coconut source)
    SASS = "sass"  #222 (line in Coconut source)
    Scala = "scala"  #223 (line in Coconut source)
    ShaderLab = "shaderlab"  #224 (line in Coconut source)
    ShellScript = "shellscript"  #225 (line in Coconut source)
    SQL = "sql"  #226 (line in Coconut source)
    Swift = "swift"  #227 (line in Coconut source)
    TypeScript = "typescript"  #228 (line in Coconut source)
    TypeScriptReact = "typescriptreact"  #229 (line in Coconut source)
    TeX = "tex"  #230 (line in Coconut source)
    VisualBasic = "vb"  #231 (line in Coconut source)
    XML = "xml"  #232 (line in Coconut source)
    XSL = "xsl"  #233 (line in Coconut source)
    YAML = "yaml"  #234 (line in Coconut source)


class MarkupKind(str, Enum):  #237 (line in Coconut source)
    """
    Describes the content type that a client supports in various result literals like
    `Hover`, `ParameterInfo` or `CompletionItem`.
    """  #241 (line in Coconut source)
    PlainText = "plaintext"  #242 (line in Coconut source)
    Markdown = "markdown"  #243 (line in Coconut source)


class MessageType(int, Enum):  #246 (line in Coconut source)
    """The message type."""  #247 (line in Coconut source)
    Error = 1  #248 (line in Coconut source)
    Warning = 2  #249 (line in Coconut source)
    Info = 3  #250 (line in Coconut source)
    Log = 4  #251 (line in Coconut source)
    Debug = 5  #252 (line in Coconut source)


class MonikerKind(str, Enum):  #255 (line in Coconut source)
    """The moniker kind."""  #256 (line in Coconut source)
    Import = "import"  #257 (line in Coconut source)
    Export = "export"  #258 (line in Coconut source)
    Local = "local"  #259 (line in Coconut source)


class NotebookCellKind(int, Enum):  #262 (line in Coconut source)
    """A notebook cell kind."""  #263 (line in Coconut source)
    Markup = 1  #264 (line in Coconut source)
    Code = 2  #265 (line in Coconut source)


class PositionEncodingKind(str, Enum):  #268 (line in Coconut source)
    """A set of predefined position encoding kinds."""  #269 (line in Coconut source)
    UTF8 = "utf-8"  #270 (line in Coconut source)
    UTF16 = "utf-16"  #271 (line in Coconut source)
    UTF32 = "utf-32"  #272 (line in Coconut source)


class PrepareSupportDefaultBehavior(int, Enum):  #275 (line in Coconut source)
    Identifier = 1  #276 (line in Coconut source)


class ResourceOperationKind(str, Enum):  #279 (line in Coconut source)
    Create = "create"  #280 (line in Coconut source)
    Rename = "rename"  #281 (line in Coconut source)
    Delete = "delete"  #282 (line in Coconut source)


class SemanticTokenModifiers(str, Enum):  #285 (line in Coconut source)
    """
    A set of predefined token modifiers. This set is not fixed an clients can specify
    additional token types via the corresponding client capabilities.
    """  #289 (line in Coconut source)
    Declaration = "declaration"  #290 (line in Coconut source)
    Definition = "definition"  #291 (line in Coconut source)
    Readonly = "readonly"  #292 (line in Coconut source)
    Static = "static"  #293 (line in Coconut source)
    Deprecated = "deprecated"  #294 (line in Coconut source)
    Abstract = "abstract"  #295 (line in Coconut source)
    Async = "async"  #296 (line in Coconut source)
    Modification = "modification"  #297 (line in Coconut source)
    Documentation = "documentation"  #298 (line in Coconut source)
    DefaultLibrary = "defaultLibrary"  #299 (line in Coconut source)


class SemanticTokenTypes(str, Enum):  #302 (line in Coconut source)
    """
    A set of predefined token types. This set is not fixed an clients can specify
    additional token types via the corresponding client capabilities.
    """  #306 (line in Coconut source)
    Namespace = "namespace"  #307 (line in Coconut source)
    Type = "type"  #308 (line in Coconut source)
    Class = "class"  #309 (line in Coconut source)
    Enum = "enum"  #310 (line in Coconut source)
    Interface = "interface"  #311 (line in Coconut source)
    Struct = "struct"  #312 (line in Coconut source)
    TypeParameter = "typeParameter"  #313 (line in Coconut source)
    Parameter = "parameter"  #314 (line in Coconut source)
    Variable = "variable"  #315 (line in Coconut source)
    Property = "property"  #316 (line in Coconut source)
    EnumMember = "enumMember"  #317 (line in Coconut source)
    Event = "event"  #318 (line in Coconut source)
    Function = "function"  #319 (line in Coconut source)
    Method = "method"  #320 (line in Coconut source)
    Macro = "macro"  #321 (line in Coconut source)
    Keyword = "keyword"  #322 (line in Coconut source)
    Modifier = "modifier"  #323 (line in Coconut source)
    Comment = "comment"  #324 (line in Coconut source)
    String = "string"  #325 (line in Coconut source)
    Number = "number"  #326 (line in Coconut source)
    Regexp = "regexp"  #327 (line in Coconut source)
    Operator = "operator"  #328 (line in Coconut source)
    Decorator = "decorator"  #329 (line in Coconut source)


class SignatureHelpTriggerKind(int, Enum):  #332 (line in Coconut source)
    """How a signature help was triggered."""  #333 (line in Coconut source)
    Invoked = 1  #334 (line in Coconut source)
    TriggerCharacter = 2  #335 (line in Coconut source)
    ContentChange = 3  #336 (line in Coconut source)


class SymbolKind(int, Enum):  #339 (line in Coconut source)
    """A symbol kind."""  #340 (line in Coconut source)
    File = 1  #341 (line in Coconut source)
    Module = 2  #342 (line in Coconut source)
    Namespace = 3  #343 (line in Coconut source)
    Package = 4  #344 (line in Coconut source)
    Class = 5  #345 (line in Coconut source)
    Method = 6  #346 (line in Coconut source)
    Property = 7  #347 (line in Coconut source)
    Field = 8  #348 (line in Coconut source)
    Constructor = 9  #349 (line in Coconut source)
    Enum = 10  #350 (line in Coconut source)
    Interface = 11  #351 (line in Coconut source)
    Function = 12  #352 (line in Coconut source)
    Variable = 13  #353 (line in Coconut source)
    Constant = 14  #354 (line in Coconut source)
    String = 15  #355 (line in Coconut source)
    Number = 16  #356 (line in Coconut source)
    Boolean = 17  #357 (line in Coconut source)
    Array = 18  #358 (line in Coconut source)
    Object = 19  #359 (line in Coconut source)
    Key = 20  #360 (line in Coconut source)
    Null = 21  #361 (line in Coconut source)
    EnumMember = 22  #362 (line in Coconut source)
    Struct = 23  #363 (line in Coconut source)
    Event = 24  #364 (line in Coconut source)
    Operator = 25  #365 (line in Coconut source)
    TypeParameter = 26  #366 (line in Coconut source)


class SymbolTag(int, Enum):  #369 (line in Coconut source)
    """Symbol tags are extra annotations that tweak the rendering of a symbol."""  #370 (line in Coconut source)
    Deprecated = 1  #371 (line in Coconut source)


class TextDocumentSaveReason(int, Enum):  #374 (line in Coconut source)
    """Represents reasons why a text document is saved."""  #375 (line in Coconut source)
    Manual = 1  #376 (line in Coconut source)
    AfterDelay = 2  #377 (line in Coconut source)
    FocusOut = 3  #378 (line in Coconut source)


class TextDocumentSyncKind(int, Enum):  #381 (line in Coconut source)
    """
    Defines how the host (editor) should sync document changes to the language server.
    """  #384 (line in Coconut source)
    None_ = 0  #385 (line in Coconut source)
    Full = 1  #386 (line in Coconut source)
    Incremental = 2  #387 (line in Coconut source)


class TokenFormat(str, Enum):  #390 (line in Coconut source)
    Relative = "relative"  #391 (line in Coconut source)


class TraceValue(str, Enum):  #394 (line in Coconut source)
    Off = "off"  #395 (line in Coconut source)
    Messages = "messages"  #396 (line in Coconut source)
    Verbose = "verbose"  #397 (line in Coconut source)


class UniquenessLevel(str, Enum):  #400 (line in Coconut source)
    """Moniker uniqueness level to define scope of the moniker."""  #401 (line in Coconut source)
    Document = "document"  #402 (line in Coconut source)
    Project = "project"  #403 (line in Coconut source)
    Group = "group"  #404 (line in Coconut source)
    Scheme = "scheme"  #405 (line in Coconut source)
    Global = "global"  #406 (line in Coconut source)


class WatchKind(int, Enum):  #409 (line in Coconut source)
    Create = 1  #410 (line in Coconut source)
    Change = 2  #411 (line in Coconut source)
    Delete = 4  #412 (line in Coconut source)


__all__ = [  #415 (line in Coconut source)
    "CodeActionKind",  #416 (line in Coconut source)
    "CodeActionTriggerKind",  #417 (line in Coconut source)
    "CompletionItemKind",  #418 (line in Coconut source)
    "CompletionItemTag",  #419 (line in Coconut source)
    "CompletionTriggerKind",  #420 (line in Coconut source)
    "DiagnosticSeverity",  #421 (line in Coconut source)
    "DiagnosticTag",  #422 (line in Coconut source)
    "DocumentDiagnosticReportKind",  #423 (line in Coconut source)
    "DocumentHighlightKind",  #424 (line in Coconut source)
    "ErrorCodes",  #425 (line in Coconut source)
    "FailureHandlingKind",  #426 (line in Coconut source)
    "FileChangeType",  #427 (line in Coconut source)
    "FileOperationPatternKind",  #428 (line in Coconut source)
    "FoldingRangeKind",  #429 (line in Coconut source)
    "InlayHintKind",  #430 (line in Coconut source)
    "InlineCompletionTriggerKind",  #431 (line in Coconut source)
    "InsertTextFormat",  #432 (line in Coconut source)
    "InsertTextMode",  #433 (line in Coconut source)
    "LanguageKind",  #434 (line in Coconut source)
    "LSPErrorCodes",  #435 (line in Coconut source)
    "MarkupKind",  #436 (line in Coconut source)
    "MessageType",  #437 (line in Coconut source)
    "MonikerKind",  #438 (line in Coconut source)
    "NotebookCellKind",  #439 (line in Coconut source)
    "PositionEncodingKind",  #440 (line in Coconut source)
    "PrepareSupportDefaultBehavior",  #441 (line in Coconut source)
    "ResourceOperationKind",  #442 (line in Coconut source)
    "SemanticTokenModifiers",  #443 (line in Coconut source)
    "SemanticTokenTypes",  #444 (line in Coconut source)
    "SignatureHelpTriggerKind",  #445 (line in Coconut source)
    "SymbolKind",  #446 (line in Coconut source)
    "SymbolTag",  #447 (line in Coconut source)
    "TextDocumentSaveReason",  #448 (line in Coconut source)
    "TextDocumentSyncKind",  #449 (line in Coconut source)
    "TokenFormat",  #450 (line in Coconut source)
    "TraceValue",  #451 (line in Coconut source)
    "UniquenessLevel",  #452 (line in Coconut source)
    "WatchKind"]  #453 (line in Coconut source)
