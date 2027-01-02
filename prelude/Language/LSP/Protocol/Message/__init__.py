#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43a07be0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Language/LSP/Protocol/Message/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Protocol.Message: the messages that carry the protocol's types,
and its methods, by Haskell's names: SMethod_TextDocumentHover.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message.Method")  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import *  # NOQA (re-exported)  #6 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #6 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message.Methods")  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Methods import *  # NOQA (re-exported)  #7 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #7 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message.Parsing")  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Parsing import *  # NOQA (re-exported)  #8 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #8 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message.Registration")  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Registration import *  # NOQA (re-exported)  #9 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #9 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message.Types")  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Types import *  # NOQA (re-exported)  #10 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #10 (line in Coconut source)


__all__ = [  #13 (line in Coconut source)
    "CustomMethod",  #14 (line in Coconut source)
    "Direction",  #15 (line in Coconut source)
    "FromClientMess",  #16 (line in Coconut source)
    "FromClientMessage",  #17 (line in Coconut source)
    "FromClientRsp",  #18 (line in Coconut source)
    "FromServerMess",  #19 (line in Coconut source)
    "FromServerMessage",  #20 (line in Coconut source)
    "FromServerRsp",  #21 (line in Coconut source)
    "isOptionalMethod",  #22 (line in Coconut source)
    "LookupFunc",  #23 (line in Coconut source)
    "LspId",  #24 (line in Coconut source)
    "Method",  #25 (line in Coconut source)
    "methodNamed",  #26 (line in Coconut source)
    "Notification",  #27 (line in Coconut source)
    "parseClientMessage",  #28 (line in Coconut source)
    "parseMessage",  #29 (line in Coconut source)
    "parseResponse",  #30 (line in Coconut source)
    "parseServerMessage",  #31 (line in Coconut source)
    "Request",  #32 (line in Coconut source)
    "ResponseError",  #33 (line in Coconut source)
    "SMethod_CallHierarchyIncomingCalls",  #34 (line in Coconut source)
    "SMethod_CallHierarchyOutgoingCalls",  #35 (line in Coconut source)
    "SMethod_CancelRequest",  #36 (line in Coconut source)
    "SMethod_ClientRegisterCapability",  #37 (line in Coconut source)
    "SMethod_ClientUnregisterCapability",  #38 (line in Coconut source)
    "SMethod_CodeActionResolve",  #39 (line in Coconut source)
    "SMethod_CodeLensResolve",  #40 (line in Coconut source)
    "SMethod_CompletionItemResolve",  #41 (line in Coconut source)
    "SMethod_CustomMethod",  #42 (line in Coconut source)
    "SMethod_DocumentLinkResolve",  #43 (line in Coconut source)
    "SMethod_Exit",  #44 (line in Coconut source)
    "SMethod_Initialize",  #45 (line in Coconut source)
    "SMethod_Initialized",  #46 (line in Coconut source)
    "SMethod_InlayHintResolve",  #47 (line in Coconut source)
    "SMethod_LogTrace",  #48 (line in Coconut source)
    "SMethod_NotebookDocumentDidChange",  #49 (line in Coconut source)
    "SMethod_NotebookDocumentDidClose",  #50 (line in Coconut source)
    "SMethod_NotebookDocumentDidOpen",  #51 (line in Coconut source)
    "SMethod_NotebookDocumentDidSave",  #52 (line in Coconut source)
    "SMethod_Progress",  #53 (line in Coconut source)
    "SMethod_SetTrace",  #54 (line in Coconut source)
    "SMethod_Shutdown",  #55 (line in Coconut source)
    "SMethod_TelemetryEvent",  #56 (line in Coconut source)
    "SMethod_TextDocumentCodeAction",  #57 (line in Coconut source)
    "SMethod_TextDocumentCodeLens",  #58 (line in Coconut source)
    "SMethod_TextDocumentColorPresentation",  #59 (line in Coconut source)
    "SMethod_TextDocumentCompletion",  #60 (line in Coconut source)
    "SMethod_TextDocumentDeclaration",  #61 (line in Coconut source)
    "SMethod_TextDocumentDefinition",  #62 (line in Coconut source)
    "SMethod_TextDocumentDiagnostic",  #63 (line in Coconut source)
    "SMethod_TextDocumentDidChange",  #64 (line in Coconut source)
    "SMethod_TextDocumentDidClose",  #65 (line in Coconut source)
    "SMethod_TextDocumentDidOpen",  #66 (line in Coconut source)
    "SMethod_TextDocumentDidSave",  #67 (line in Coconut source)
    "SMethod_TextDocumentDocumentColor",  #68 (line in Coconut source)
    "SMethod_TextDocumentDocumentHighlight",  #69 (line in Coconut source)
    "SMethod_TextDocumentDocumentLink",  #70 (line in Coconut source)
    "SMethod_TextDocumentDocumentSymbol",  #71 (line in Coconut source)
    "SMethod_TextDocumentFoldingRange",  #72 (line in Coconut source)
    "SMethod_TextDocumentFormatting",  #73 (line in Coconut source)
    "SMethod_TextDocumentHover",  #74 (line in Coconut source)
    "SMethod_TextDocumentImplementation",  #75 (line in Coconut source)
    "SMethod_TextDocumentInlayHint",  #76 (line in Coconut source)
    "SMethod_TextDocumentInlineCompletion",  #77 (line in Coconut source)
    "SMethod_TextDocumentInlineValue",  #78 (line in Coconut source)
    "SMethod_TextDocumentLinkedEditingRange",  #79 (line in Coconut source)
    "SMethod_TextDocumentMoniker",  #80 (line in Coconut source)
    "SMethod_TextDocumentOnTypeFormatting",  #81 (line in Coconut source)
    "SMethod_TextDocumentPrepareCallHierarchy",  #82 (line in Coconut source)
    "SMethod_TextDocumentPrepareRename",  #83 (line in Coconut source)
    "SMethod_TextDocumentPrepareTypeHierarchy",  #84 (line in Coconut source)
    "SMethod_TextDocumentPublishDiagnostics",  #85 (line in Coconut source)
    "SMethod_TextDocumentRangeFormatting",  #86 (line in Coconut source)
    "SMethod_TextDocumentRangesFormatting",  #87 (line in Coconut source)
    "SMethod_TextDocumentReferences",  #88 (line in Coconut source)
    "SMethod_TextDocumentRename",  #89 (line in Coconut source)
    "SMethod_TextDocumentSelectionRange",  #90 (line in Coconut source)
    "SMethod_TextDocumentSemanticTokensFull",  #91 (line in Coconut source)
    "SMethod_TextDocumentSemanticTokensFullDelta",  #92 (line in Coconut source)
    "SMethod_TextDocumentSemanticTokensRange",  #93 (line in Coconut source)
    "SMethod_TextDocumentSignatureHelp",  #94 (line in Coconut source)
    "SMethod_TextDocumentTypeDefinition",  #95 (line in Coconut source)
    "SMethod_TextDocumentWillSave",  #96 (line in Coconut source)
    "SMethod_TextDocumentWillSaveWaitUntil",  #97 (line in Coconut source)
    "SMethod_TypeHierarchySubtypes",  #98 (line in Coconut source)
    "SMethod_TypeHierarchySupertypes",  #99 (line in Coconut source)
    "SMethod_WindowLogMessage",  #100 (line in Coconut source)
    "SMethod_WindowShowDocument",  #101 (line in Coconut source)
    "SMethod_WindowShowMessage",  #102 (line in Coconut source)
    "SMethod_WindowShowMessageRequest",  #103 (line in Coconut source)
    "SMethod_WindowWorkDoneProgressCancel",  #104 (line in Coconut source)
    "SMethod_WindowWorkDoneProgressCreate",  #105 (line in Coconut source)
    "SMethod_WorkspaceApplyEdit",  #106 (line in Coconut source)
    "SMethod_WorkspaceCodeLensRefresh",  #107 (line in Coconut source)
    "SMethod_WorkspaceConfiguration",  #108 (line in Coconut source)
    "SMethod_WorkspaceDiagnostic",  #109 (line in Coconut source)
    "SMethod_WorkspaceDiagnosticRefresh",  #110 (line in Coconut source)
    "SMethod_WorkspaceDidChangeConfiguration",  #111 (line in Coconut source)
    "SMethod_WorkspaceDidChangeWatchedFiles",  #112 (line in Coconut source)
    "SMethod_WorkspaceDidChangeWorkspaceFolders",  #113 (line in Coconut source)
    "SMethod_WorkspaceDidCreateFiles",  #114 (line in Coconut source)
    "SMethod_WorkspaceDidDeleteFiles",  #115 (line in Coconut source)
    "SMethod_WorkspaceDidRenameFiles",  #116 (line in Coconut source)
    "SMethod_WorkspaceExecuteCommand",  #117 (line in Coconut source)
    "SMethod_WorkspaceFoldingRangeRefresh",  #118 (line in Coconut source)
    "SMethod_WorkspaceInlayHintRefresh",  #119 (line in Coconut source)
    "SMethod_WorkspaceInlineValueRefresh",  #120 (line in Coconut source)
    "SMethod_WorkspaceSemanticTokensRefresh",  #121 (line in Coconut source)
    "SMethod_WorkspaceSymbol",  #122 (line in Coconut source)
    "SMethod_WorkspaceSymbolResolve",  #123 (line in Coconut source)
    "SMethod_WorkspaceWillCreateFiles",  #124 (line in Coconut source)
    "SMethod_WorkspaceWillDeleteFiles",  #125 (line in Coconut source)
    "SMethod_WorkspaceWillRenameFiles",  #126 (line in Coconut source)
    "SMethod_WorkspaceWorkspaceFolders",  #127 (line in Coconut source)
    "TMessage",  #128 (line in Coconut source)
    "TNotificationMessage",  #129 (line in Coconut source)
    "toUntypedRegistration",  #130 (line in Coconut source)
    "toUntypedUnregistration",  #131 (line in Coconut source)
    "TRegistration",  #132 (line in Coconut source)
    "toSomeRegistration",  #133 (line in Coconut source)
    "TRequestMessage",  #134 (line in Coconut source)
    "TResponseError",  #135 (line in Coconut source)
    "TResponseMessage",  #136 (line in Coconut source)
    "TUnregistration"]  #137 (line in Coconut source)
