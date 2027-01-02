#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc84ab4ce

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Language/LSP/Protocol/Capabilities.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Protocol.Capabilities: what a client or server can do, and where
it says so for each method.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #10 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #11 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #11 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #12 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #13 (line in Coconut source)
from prelude.Data.Maybe import isJust  #13 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import CustomMethod  #14 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import Method  #14 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Types")  # NOQA (the types of every capability)  #15 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import *  # NOQA (the types of every capability)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (the types of every capability)  #15 (line in Coconut source)


@deriving(Ord)  #18 (line in Coconut source)
class LSPVersion(_coconut.NamedTuple("LSPVersion", [("major", 'int'), ("minor", 'int')])):  #19 (line in Coconut source)
    """
    data LSPVersion = LSPVersion Int Int
    """  #22 (line in Coconut source)


    # the capabilities of clients, by section and field
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('major', 'minor')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        major: int  #19 (line in Coconut source)
        minor: int  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (major, minor,) = _coconut.data_field_getters(2)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('major', 'minor'))  #19 (line in Coconut source)

_CLIENT: T.Mapping[str, (_coconut.typing.Tuple[str, str])] = {**{  #26 (line in Coconut source)
        "textDocument/" + method: ("textDocument", name)  #28 (line in Coconut source)
        for name, methods in {  #29 (line in Coconut source)
            "declaration": "declaration",  #30 (line in Coconut source)
            "implementation": "implementation",  #31 (line in Coconut source)
            "typeDefinition": "typeDefinition",  #32 (line in Coconut source)
            "hover": "hover",  #33 (line in Coconut source)
            "signatureHelp": "signatureHelp",  #34 (line in Coconut source)
            "definition": "definition",  #35 (line in Coconut source)
            "references": "references",  #36 (line in Coconut source)
            "documentHighlight": "documentHighlight",  #37 (line in Coconut source)
            "documentSymbol": "documentSymbol",  #38 (line in Coconut source)
            "foldingRange": "foldingRange",  #39 (line in Coconut source)
            "selectionRange": "selectionRange",  #40 (line in Coconut source)
            "moniker": "moniker",  #41 (line in Coconut source)
            "completion": "completion",  #42 (line in Coconut source)
            "codeAction": "codeAction",  #43 (line in Coconut source)
            "codeLens": "codeLens",  #44 (line in Coconut source)
            "documentLink": "documentLink",  #45 (line in Coconut source)
            "colorProvider": "documentColor colorPresentation",  #46 (line in Coconut source)
            "formatting": "formatting",  #47 (line in Coconut source)
            "rangeFormatting": "rangeFormatting rangesFormatting",  #48 (line in Coconut source)
            "onTypeFormatting": "onTypeFormatting",  #49 (line in Coconut source)
            "rename": "rename prepareRename",  #50 (line in Coconut source)
            "callHierarchy": "prepareCallHierarchy",  #51 (line in Coconut source)
            "linkedEditingRange": "linkedEditingRange",  #52 (line in Coconut source)
            "semanticTokens": "semanticTokens/full semanticTokens/full/delta semanticTokens/range",  #53 (line in Coconut source)
            "typeHierarchy": "prepareTypeHierarchy",  #54 (line in Coconut source)
            "inlineValue": "inlineValue",  #55 (line in Coconut source)
            "inlayHint": "inlayHint",  #56 (line in Coconut source)
            "inlineCompletion": "inlineCompletion",  #57 (line in Coconut source)
            "diagnostic": "diagnostic",  #58 (line in Coconut source)
            "synchronization": "didOpen didChange didClose didSave willSave willSaveWaitUntil",  #59 (line in Coconut source)
            "publishDiagnostics": "publishDiagnostics"  #60 (line in Coconut source)
        }.items()  #61 (line in Coconut source)
        for method in methods.split()},  #62 (line in Coconut source)
    "completionItem/resolve": ("textDocument", "completion"),  #64 (line in Coconut source)
    "codeAction/resolve": ("textDocument", "codeAction"),  #65 (line in Coconut source)
    "codeLens/resolve": ("textDocument", "codeLens"),  #66 (line in Coconut source)
    "documentLink/resolve": ("textDocument", "documentLink"),  #67 (line in Coconut source)
    "inlayHint/resolve": ("textDocument", "inlayHint"),  #68 (line in Coconut source)
    "callHierarchy/incomingCalls": ("textDocument", "callHierarchy"),  #69 (line in Coconut source)
    "callHierarchy/outgoingCalls": ("textDocument", "callHierarchy"),  #70 (line in Coconut source)
    "typeHierarchy/subtypes": ("textDocument", "typeHierarchy"),  #71 (line in Coconut source)
    "typeHierarchy/supertypes": ("textDocument", "typeHierarchy"),  #72 (line in Coconut source)
    "workspace/executeCommand": ("workspace", "executeCommand"),  #73 (line in Coconut source)
    "workspace/codeLens/refresh": ("workspace", "codeLens"),  #74 (line in Coconut source)
    "workspace/symbol": ("workspace", "symbol"),  #75 (line in Coconut source)
    "workspaceSymbol/resolve": ("workspace", "symbol"),  #76 (line in Coconut source)
    "workspace/semanticTokens/refresh": ("workspace", "semanticTokens"),  #77 (line in Coconut source)
    "workspace/inlineValue/refresh": ("workspace", "inlineValue"),  #78 (line in Coconut source)
    "workspace/inlayHint/refresh": ("workspace", "inlayHint"),  #79 (line in Coconut source)
    "workspace/foldingRange/refresh": ("workspace", "foldingRange"),  #80 (line in Coconut source)
    "workspace/diagnostic": ("workspace", "diagnostics"),  #81 (line in Coconut source)
    "workspace/diagnostic/refresh": ("workspace", "diagnostics"),  #82 (line in Coconut source)
    "workspace/workspaceFolders": ("workspace", "workspaceFolders"),  #83 (line in Coconut source)
    "workspace/willCreateFiles": ("workspace", "fileOperations"),  #84 (line in Coconut source)
    "workspace/willRenameFiles": ("workspace", "fileOperations"),  #85 (line in Coconut source)
    "workspace/willDeleteFiles": ("workspace", "fileOperations"),  #86 (line in Coconut source)
    "workspace/didCreateFiles": ("workspace", "fileOperations"),  #87 (line in Coconut source)
    "workspace/didRenameFiles": ("workspace", "fileOperations"),  #88 (line in Coconut source)
    "workspace/didDeleteFiles": ("workspace", "fileOperations"),  #89 (line in Coconut source)
    "workspace/didChangeConfiguration": ("workspace", "didChangeConfiguration"),  #90 (line in Coconut source)
    "workspace/didChangeWatchedFiles": ("workspace", "didChangeWatchedFiles"),  #91 (line in Coconut source)
    "workspace/configuration": ("workspace", "configuration"),  #92 (line in Coconut source)
    "workspace/applyEdit": ("workspace", "applyEdit"),  #93 (line in Coconut source)
    "window/workDoneProgress/create": ("window", "workDoneProgress"),  #94 (line in Coconut source)
    "window/workDoneProgress/cancel": ("window", "workDoneProgress"),  #95 (line in Coconut source)
    "window/showDocument": ("window", "showDocument"),  #96 (line in Coconut source)
    "window/showMessageRequest": ("window", "showMessage"),  #97 (line in Coconut source)
    "window/showMessage": ("window", "showMessage"),  #98 (line in Coconut source)
    "notebookDocument/didOpen": ("notebookDocument", "synchronization"),  #99 (line in Coconut source)
    "notebookDocument/didChange": ("notebookDocument", "synchronization"),  #100 (line in Coconut source)
    "notebookDocument/didSave": ("notebookDocument", "synchronization"),  #101 (line in Coconut source)
    "notebookDocument/didClose": ("notebookDocument", "synchronization")}  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)

# and those of servers
_SERVER: T.Mapping[str, str] = {  #106 (line in Coconut source)
    "textDocument/rangesFormatting": "documentRangeFormattingProvider",  #107 (line in Coconut source)
    "textDocument/documentColor": "colorProvider",  #108 (line in Coconut source)
    "textDocument/colorPresentation": "colorProvider",  #109 (line in Coconut source)
    "textDocument/formatting": "documentFormattingProvider",  #110 (line in Coconut source)
    "textDocument/rangeFormatting": "documentRangeFormattingProvider",  #111 (line in Coconut source)
    "textDocument/onTypeFormatting": "documentOnTypeFormattingProvider",  #112 (line in Coconut source)
    "textDocument/prepareRename": "renameProvider",  #113 (line in Coconut source)
    "textDocument/prepareCallHierarchy": "callHierarchyProvider",  #114 (line in Coconut source)
    "textDocument/prepareTypeHierarchy": "typeHierarchyProvider",  #115 (line in Coconut source)
    "textDocument/semanticTokens/full": "semanticTokensProvider",  #116 (line in Coconut source)
    "textDocument/semanticTokens/full/delta": "semanticTokensProvider",  #117 (line in Coconut source)
    "textDocument/semanticTokens/range": "semanticTokensProvider",  #118 (line in Coconut source)
    "textDocument/didOpen": "textDocumentSync",  #119 (line in Coconut source)
    "textDocument/didChange": "textDocumentSync",  #120 (line in Coconut source)
    "textDocument/didClose": "textDocumentSync",  #121 (line in Coconut source)
    "textDocument/didSave": "textDocumentSync",  #122 (line in Coconut source)
    "textDocument/willSave": "textDocumentSync",  #123 (line in Coconut source)
    "textDocument/willSaveWaitUntil": "textDocumentSync",  #124 (line in Coconut source)
    "notebookDocument/didOpen": "notebookDocumentSync",  #125 (line in Coconut source)
    "notebookDocument/didChange": "notebookDocumentSync",  #126 (line in Coconut source)
    "notebookDocument/didSave": "notebookDocumentSync",  #127 (line in Coconut source)
    "notebookDocument/didClose": "notebookDocumentSync",  #128 (line in Coconut source)
    "workspace/executeCommand": "executeCommandProvider",  #129 (line in Coconut source)
    "workspace/symbol": "workspaceSymbolProvider",  #130 (line in Coconut source)
    "workspaceSymbol/resolve": "workspaceSymbolProvider",  #131 (line in Coconut source)
    "workspace/diagnostic": "diagnosticProvider",  #132 (line in Coconut source)
    "workspace/diagnostic/refresh": "diagnosticProvider",  #133 (line in Coconut source)
    "workspace/codeLens/refresh": "codeLensProvider",  #134 (line in Coconut source)
    "workspace/semanticTokens/refresh": "semanticTokensProvider",  #135 (line in Coconut source)
    "workspace/inlineValue/refresh": "inlineValueProvider",  #136 (line in Coconut source)
    "workspace/inlayHint/refresh": "inlayHintProvider",  #137 (line in Coconut source)
    "workspace/foldingRange/refresh": "foldingRangeProvider",  #138 (line in Coconut source)
    "callHierarchy/incomingCalls": "callHierarchyProvider",  #139 (line in Coconut source)
    "callHierarchy/outgoingCalls": "callHierarchyProvider",  #140 (line in Coconut source)
    "typeHierarchy/subtypes": "typeHierarchyProvider",  #141 (line in Coconut source)
    "typeHierarchy/supertypes": "typeHierarchyProvider",  #142 (line in Coconut source)
    "completionItem/resolve": "completionProvider"}  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


_EMPTY: T.Mapping[str, T.Any] = {  #147 (line in Coconut source)
    "textDocument": TextDocumentClientCapabilities(),  #148 (line in Coconut source)
    "workspace": WorkspaceClientCapabilities(),  #149 (line in Coconut source)
    "window": WindowClientCapabilities()}  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def clientCapability(m: Method) -> Lens:  #154 (line in Coconut source)
    """
    clientCapability :: SMethod m -> Lens' ClientCapabilities (Maybe (ClientCapability m))
    -- always Nothing for a method that needs no capability
    """  #158 (line in Coconut source)
    _coconut_where_found_0 = _CLIENT.get(m.method)  #160 (line in Coconut source)


    if _coconut_where_found_0 is not None:  #159 (line in Coconut source)
        return _coconut_tail_call_of(_in_section)(*_coconut_where_found_0)  #159 (line in Coconut source)
    return _no_capability  #159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(clientCapability)  #154 (line in Coconut source)


_no_capability = lens(const(nothing), lambda x, _new: x)  #163 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _in_section(section: str, name: str) -> Lens:  #166 (line in Coconut source)

        if _coconut.bool():  #168 (line in Coconut source)
            return lens(_coconut_forward_compose(_coconut.operator.attrgetter("notebookDocument"),  #168 (line in Coconut source)
                _coconut.operator.methodcaller("__fmap__", ((lambda _coconut_obj: _coconut_obj.synchronization) if TYPE_CHECKING else _coconut.operator.attrgetter("synchronization")))),  #169 (line in Coconut source)
                lambda caps, new: caps._replace(  #170 (line in Coconut source)
                    notebookDocument=new.__fmap__(NotebookDocumentClientCapabilities)))  #171 (line in Coconut source)
        return lens(  #174 (line in Coconut source)
            lambda caps: getattr(caps, section).__bind__(_coconut_complex_partial(getattr, {1: name}, 2, ())),  #175 (line in Coconut source)
            lambda caps, new: caps._replace(**{  #176 (line in Coconut source)
                    section: Just(  #178 (line in Coconut source)
                        fromMaybe(_EMPTY[section], getattr(caps, section))  #179 (line in Coconut source)
                        ._replace(**{name: new}))}))  #180 (line in Coconut source)


else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('0 section, name', {"section": 'str', "name": 'str', "return": 'Lens'})  #166 (line in Coconut source)
    def _in_section(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        if not _coconut_match_check_0:  #168 (line in Coconut source)
            if _coconut_match_args_len == 2:  #168 (line in Coconut source)
                if _coconut_match_args[0] == ("notebookDocument"):  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)

                return _coconut_tail_call_of(lens)(_coconut_forward_compose(_coconut.operator.attrgetter("notebookDocument"),  #168 (line in Coconut source)
                    _coconut.operator.methodcaller("__fmap__", ((lambda _coconut_obj: _coconut_obj.synchronization) if TYPE_CHECKING else _coconut.operator.attrgetter("synchronization")))),  #169 (line in Coconut source)
                    lambda caps, new: caps._replace(  #170 (line in Coconut source)
                        notebookDocument=new.__fmap__(NotebookDocumentClientCapabilities)))  #171 (line in Coconut source)

        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("section" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("section")  #174 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #174 (line in Coconut source)
                _coconut_match_set_name_section = _coconut_match_temp_0  #174 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                section = _coconut_match_set_name_section  #174 (line in Coconut source)
                name = _coconut_match_set_name_name  #174 (line in Coconut source)

                return _coconut_tail_call_of(lens)(  #174 (line in Coconut source)
                    lambda caps: getattr(caps, section).__bind__(_coconut_complex_partial(getattr, {1: name}, 2, ())),  #175 (line in Coconut source)
                    lambda caps, new: caps._replace(**{  #176 (line in Coconut source)
                            section: Just(  #178 (line in Coconut source)
                                fromMaybe(_EMPTY[section], getattr(caps, section))  #179 (line in Coconut source)
                                ._replace(**{name: new}))}))  #180 (line in Coconut source)



        if _coconut_match_check_0 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_section', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)




@_coconut_tco  #187 (line in Coconut source)
def dynamicRegistrationSupported(m: Method, caps: ClientCapabilities) -> bool:  #187 (line in Coconut source)
    """
    dynamicRegistrationSupported :: SMethod m -> ClientCapabilities -> Bool
    -- whether registerCapability can be used for a method with this client
    """  #191 (line in Coconut source)
    if (isinstance)(m, CustomMethod):  #193 (line in Coconut source)
        return False  #193 (line in Coconut source)
    if not (m.registrationOptions is not None):  #194 (line in Coconut source)
        return False  #194 (line in Coconut source)
    return _coconut_tail_call_of(_is_dynamic)(view(clientCapability(m), caps))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dynamicRegistrationSupported)  #187 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    def _is_dynamic(capability: Maybe[T.Any]) -> bool:  #199 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #199 (line in Coconut source)
            if _coconut.isinstance(capability, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(capability, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #199 (line in Coconut source)
                pass  #199 (line in Coconut source)
            else:  #199 (line in Coconut source)
                _coconut.match_must_be_total(capability)  #199 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        if _coconut.isinstance(capability, Just):  #201 (line in Coconut source)
            _coconut_case_capability_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(capability))[0]  #201 (line in Coconut source)
            return getattr(_coconut_case_capability_0, "dynamicRegistration", nothing) == Just(True)  #202 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
        if _coconut.is_instance(capability, _coconut_case_instance_0):  #203 (line in Coconut source)
            return False  #203 (line in Coconut source)


        raise _coconut.NotImplementedError  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_match_params('1 capability', {"capability": 'Maybe[T.Any]', "return": 'bool'})  #199 (line in Coconut source)
    def _is_dynamic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        if not _coconut_match_check_1:  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #201 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_capability = _coconut_match_temp_3[0]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_1 = True  #201 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #201 (line in Coconut source)
                        _coconut_match_check_1 = None  #201 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #201 (line in Coconut source)
            if _coconut_match_check_1:  #201 (line in Coconut source)
                capability = _coconut_match_set_name_capability  #201 (line in Coconut source)

                return getattr(capability, "dynamicRegistration", nothing) == Just(True)  #202 (line in Coconut source)

        if not _coconut_match_check_1:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #203 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_1 = True  #203 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #203 (line in Coconut source)
                        _coconut_match_check_1 = None  #203 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)

                return False  #203 (line in Coconut source)



        if not _coconut_match_check_1:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_dynamic', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #199 (line in Coconut source)




@_coconut_tco  #206 (line in Coconut source)
def serverCapability(m: Method) -> Lens:  #206 (line in Coconut source)
    """
    serverCapability :: SMethod m -> Lens' ServerCapabilities (Maybe (ServerCapability m))
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_server_lens)(m.method)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serverCapability)  #206 (line in Coconut source)


if TYPE_CHECKING:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def _server_lens(method: str) -> Lens:  #213 (line in Coconut source)

        if (_coconut_in)(method, _SERVER):  #215 (line in Coconut source)
            return field(_SERVER[method])  #215 (line in Coconut source)
        if _coconut.bool():  #216 (line in Coconut source)
            return _workspace_option("workspaceFolders")  #216 (line in Coconut source)
        _coconut_case_item_0 = method  #217 (line in Coconut source)
        if _coconut.bool():  #217 (line in Coconut source)
            operation = _coconut_sentinel  #217 (line in Coconut source)
            if operation.endswith("Files"):  #217 (line in Coconut source)
                return _workspace_option("fileOperations") if (  #218 (line in Coconut source)
                    operation != "didChangeWatchedFiles"  #219 (line in Coconut source)
                    ) else _no_capability  #220 (line in Coconut source)
        return _provider(*method.split("/"))  #221 (line in Coconut source)


else:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    @_coconut_match_params('0 method', {"method": 'str', "return": 'Lens'})  #213 (line in Coconut source)
    def _server_lens(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #213 (line in Coconut source)
        if not _coconut_match_check_2:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("method" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("method")  #215 (line in Coconut source)
                _coconut_match_set_name_method = _coconut_match_temp_6  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_2 = True  #215 (line in Coconut source)
            if _coconut_match_check_2:  #215 (line in Coconut source)
                method = _coconut_match_set_name_method  #215 (line in Coconut source)
                if (_coconut_in)(method, _SERVER):  #215 (line in Coconut source)

                    return _coconut_tail_call_of(field)(_SERVER[method])  #215 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    _coconut_match_check_2 = False  #215 (line in Coconut source)

        if not _coconut_match_check_2:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 1:  #216 (line in Coconut source)
                if _coconut_match_args[0] == ("workspace/workspaceFolders"):  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_2 = True  #216 (line in Coconut source)
            if _coconut_match_check_2:  #216 (line in Coconut source)

                return _coconut_tail_call_of(_workspace_option)("workspaceFolders")  #216 (line in Coconut source)

        if not _coconut_match_check_2:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 10) and (_coconut_match_args[0].startswith("workspace/")):  #217 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0][10:]  #217 (line in Coconut source)
                    _coconut_match_set_name_operation = _coconut_match_temp_7  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_2 = True  #217 (line in Coconut source)
            if _coconut_match_check_2:  #217 (line in Coconut source)
                operation = _coconut_match_set_name_operation  #217 (line in Coconut source)
                if operation.endswith("Files"):  #217 (line in Coconut source)

                    if (operation != "didChangeWatchedFiles"):  #219 (line in Coconut source)
                        return _coconut_tail_call_of(_workspace_option)("fileOperations")  #218 (line in Coconut source)
                    return _no_capability  #220 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    _coconut_match_check_2 = False  #217 (line in Coconut source)

        if not _coconut_match_check_2:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("method" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("method")  #221 (line in Coconut source)
                _coconut_match_set_name_method = _coconut_match_temp_8  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_2 = True  #221 (line in Coconut source)
            if _coconut_match_check_2:  #221 (line in Coconut source)
                method = _coconut_match_set_name_method  #221 (line in Coconut source)

                return _coconut_tail_call_of(_provider)(*method.split("/"))  #221 (line in Coconut source)



        if _coconut_match_check_2 is False:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _server_lens', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)




if TYPE_CHECKING:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def _provider(*parts: str) -> Lens:  #224 (line in Coconut source)
        """The field that's named after a method, if there is one."""  #224 (line in Coconut source)

        if _coconut.bool():  #227 (line in Coconut source)
            _coconut_case_part_0 = parts[0]  #227 (line in Coconut source)
            return _provider("textDocument", _coconut_case_part_0)  #227 (line in Coconut source)
        if _coconut.bool():  #228 (line in Coconut source)
            _coconut_case_part_1 = parts[1]  #228 (line in Coconut source)
            if (_coconut_in)(_coconut_case_part_1 + "Provider", ServerCapabilities._fields):  #228 (line in Coconut source)
                return field(_coconut_case_part_1 + "Provider")  #229 (line in Coconut source)
        _parts = parts  #230 (line in Coconut source)
        return _no_capability  #230 (line in Coconut source)


else:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    @_coconut_match_params('0 *parts', {"parts": 'str', "return": 'Lens'})  #224 (line in Coconut source)
    def _provider(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)
        """The field that's named after a method, if there is one."""  #224 (line in Coconut source)
        while True:  #224 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #224 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #224 (line in Coconut source)
            if not _coconut_match_check_3:  #227 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("part" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #227 (line in Coconut source)
                    if _coconut_match_args[1] == ("resolve"):  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_3 = True  #227 (line in Coconut source)
                if _coconut_match_check_3:  #227 (line in Coconut source)
                    part = _coconut_match_set_name_part  #227 (line in Coconut source)

                    try:  #227 (line in Coconut source)
                        _coconut_tre_check_0 = _provider is _coconut_recursive_func_0  #227 (line in Coconut source)
                    except _coconut.NameError:  #227 (line in Coconut source)
                        _coconut_tre_check_0 = False  #227 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #227 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = ("textDocument", part,), {}  #227 (line in Coconut source)
                        continue  #227 (line in Coconut source)
                    else:  #227 (line in Coconut source)
                        return _coconut_tail_call_of(_provider)("textDocument", part)  #227 (line in Coconut source)


            if not _coconut_match_check_3:  #228 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                    if _coconut_match_args[0] == ("textDocument"):  #228 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #228 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_9  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_3 = True  #228 (line in Coconut source)
                if _coconut_match_check_3:  #228 (line in Coconut source)
                    part = _coconut_match_set_name_part  #228 (line in Coconut source)
                    if (_coconut_in)(part + "Provider", ServerCapabilities._fields):  #228 (line in Coconut source)

                        return _coconut_tail_call_of(field)(part + "Provider")  #229 (line in Coconut source)
                    else:  #228 (line in Coconut source)
                        _coconut_match_check_3 = False  #228 (line in Coconut source)

            if not _coconut_match_check_3:  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
                _coconut_match_set_name__parts = _coconut_match_args[0:]  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_3 = True  #230 (line in Coconut source)
                if _coconut_match_check_3:  #230 (line in Coconut source)
                    _parts = _coconut_match_set_name__parts  #230 (line in Coconut source)

                    return _no_capability  #230 (line in Coconut source)



            if _coconut_match_check_3 is False:  #224 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _provider', _coconut_match_args, _coconut_match_kwargs)  #224 (line in Coconut source)
            return None  #224 (line in Coconut source)

    _coconut_recursive_func_0 = _provider  #224 (line in Coconut source)



@_coconut_tco  #233 (line in Coconut source)
def _workspace_option(name: str) -> Lens:  #233 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_forward_compose(_coconut.operator.attrgetter("workspace"),  #233 (line in Coconut source)
        _coconut.operator.methodcaller("__bind__", _coconut_complex_partial(getattr, {1: name}, 2, ()))),  #234 (line in Coconut source)
        lambda caps, new: caps._replace(  #235 (line in Coconut source)
            workspace=Just(  #236 (line in Coconut source)
                fromMaybe(WorkspaceOptions(), caps.workspace)._replace(**{name: new}))))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_workspace_option)  #233 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def fullClientCapsForVersionAndMethod(  #243 (line in Coconut source)
    version: LSPVersion,  #244 (line in Coconut source)
    m: Method  #245 (line in Coconut source)
    ) -> Maybe[T.Any]:  #246 (line in Coconut source)
    """
    fullClientCapsForVersionAndMethod :: LSPVersion -> SMethod m -> Maybe (ClientCapability m)
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(view)(clientCapability(m), fullClientCapsForVersion(version))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullClientCapsForVersionAndMethod)  #243 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def fullClientCapsForVersion(version: LSPVersion) -> ClientCapabilities:  #253 (line in Coconut source)
    """
    fullClientCapsForVersion :: LSPVersion -> ClientCapabilities
    -- the capabilities of a client that can do everything in a version of the protocol
    """  #257 (line in Coconut source)
    _coconut_where_dynamic_0 = _since(version, 3, 0, True)  #292 (line in Coconut source)


    return _coconut_tail_call_of(ClientCapabilities)(  #258 (line in Coconut source)
        workspace=Just(_workspace_caps(_coconut_partial(_since, version), _coconut_where_dynamic_0)),  #259 (line in Coconut source)
        textDocument=Just(_text_document_caps(_coconut_partial(_since, version), _coconut_where_dynamic_0)),  #260 (line in Coconut source)
        window=Just(  #261 (line in Coconut source)
            WindowClientCapabilities(  #262 (line in Coconut source)
                workDoneProgress=_since(version, 3, 15, True),  #263 (line in Coconut source)
                showMessage=_since(  #264 (line in Coconut source)
                    version, 3, 16, ShowMessageRequestClientCapabilities()),  #265 (line in Coconut source)
                showDocument=_since(  #267 (line in Coconut source)
                    version, 3, 16, ShowDocumentClientCapabilities(True)))),  #268 (line in Coconut source)
        general=_since(  #272 (line in Coconut source)
            version,  #273 (line in Coconut source)
            3,  #274 (line in Coconut source)
            16,  #275 (line in Coconut source)
            GeneralClientCapabilities(  #276 (line in Coconut source)
                staleRequestSupport=Just(StaleRequestSupportOptions(True, [])),  #277 (line in Coconut source)
                regularExpressions=Just(RegularExpressionsClientCapabilities("")),  #278 (line in Coconut source)
                markdown=Just(MarkdownClientCapabilities("", allowedTags=Just([]))),  #279 (line in Coconut source)
                positionEncodings=_since(version, 3, 17, [PositionEncodingKind.UTF16,]))),  #280 (line in Coconut source)
        notebookDocument=_since(  #283 (line in Coconut source)
            version,  #284 (line in Coconut source)
            3,  #285 (line in Coconut source)
            17,  #286 (line in Coconut source)
            NotebookDocumentClientCapabilities(  #287 (line in Coconut source)
                NotebookDocumentSyncClientCapabilities(_coconut_where_dynamic_0, Just(True)))))  #288 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullClientCapsForVersion)  #253 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def _since(version: LSPVersion, major: int, minor: int, x: _coconut_typevar_A_0) -> Maybe[_coconut_typevar_A_0]:  #295 (line in Coconut source)
    """Just of something that a version of the protocol already has."""  #296 (line in Coconut source)
    if version.major >= major and version.minor >= minor:  #297 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #297 (line in Coconut source)
    return nothing  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_since)  #295 (line in Coconut source)


def _symbol_kinds(since: T.Any) -> _coconut.typing.Sequence[SymbolKind]:  #300 (line in Coconut source)
    return list(SymbolKind)[:26 if isJust(since(3, 4, ())) else 18]  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol_kinds)  #300 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def _workspace_caps(  #304 (line in Coconut source)
    since: T.Any,  #305 (line in Coconut source)
    dynamic: Maybe[bool]  #306 (line in Coconut source)
    ) -> WorkspaceClientCapabilities:  #307 (line in Coconut source)
    return _coconut_tail_call_of(WorkspaceClientCapabilities)(  #308 (line in Coconut source)
        applyEdit=Just(True),  #309 (line in Coconut source)
        workspaceEdit=Just(  #310 (line in Coconut source)
            WorkspaceEditClientCapabilities(  #311 (line in Coconut source)
                documentChanges=Just(True),  #312 (line in Coconut source)
                resourceOperations=since(  #313 (line in Coconut source)
                    3,  #314 (line in Coconut source)
                    13, [  #315 (line in Coconut source)
                        ResourceOperationKind.Create,  #317 (line in Coconut source)
                        ResourceOperationKind.Delete,  #318 (line in Coconut source)
                        ResourceOperationKind.Rename]),  #319 (line in Coconut source)
                normalizesLineEndings=since(3, 16, True),  #322 (line in Coconut source)
                changeAnnotationSupport=since(  #323 (line in Coconut source)
                    3, 16, ChangeAnnotationsSupportOptions(Just(True))))),  #324 (line in Coconut source)
        didChangeConfiguration=Just(DidChangeConfigurationClientCapabilities(dynamic)),  #328 (line in Coconut source)
        didChangeWatchedFiles=Just(  #329 (line in Coconut source)
            DidChangeWatchedFilesClientCapabilities(dynamic, Just(True))),  #330 (line in Coconut source)
        symbol=Just(  #332 (line in Coconut source)
            WorkspaceSymbolClientCapabilities(  #333 (line in Coconut source)
                dynamicRegistration=dynamic,  #334 (line in Coconut source)
                symbolKind=since(  #335 (line in Coconut source)
                    3, 4, ClientSymbolKindOptions(Just(_symbol_kinds(since)))),  #336 (line in Coconut source)
                tagSupport=since(3, 16, ClientSymbolTagOptions([SymbolTag.Deprecated,])),  #338 (line in Coconut source)
                resolveSupport=since(3, 17, ClientSymbolResolveOptions([])))),  #339 (line in Coconut source)
        executeCommand=Just(ExecuteCommandClientCapabilities(dynamic)),  #342 (line in Coconut source)
        codeLens=Just(CodeLensWorkspaceClientCapabilities(Just(True))),  #343 (line in Coconut source)
        workspaceFolders=since(3, 6, True),  #344 (line in Coconut source)
        configuration=since(3, 6, True),  #345 (line in Coconut source)
        semanticTokens=since(  #346 (line in Coconut source)
            3, 16, SemanticTokensWorkspaceClientCapabilities(Just(True))),  #347 (line in Coconut source)
        inlayHint=since(3, 17, InlayHintWorkspaceClientCapabilities(Just(True))),  #349 (line in Coconut source)
        fileOperations=since(  #350 (line in Coconut source)
            3, 16, FileOperationClientCapabilities(dynamic, *([Just(True),] * 6))),  #351 (line in Coconut source)
        inlineValue=since(3, 17, InlineValueWorkspaceClientCapabilities(Just(True))),  #353 (line in Coconut source)
        diagnostics=since(3, 17, DiagnosticWorkspaceClientCapabilities(Just(True))))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_workspace_caps)  #304 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _text_document_caps(  #358 (line in Coconut source)
    since: T.Any,  #359 (line in Coconut source)
    dynamic: Maybe[bool]  #360 (line in Coconut source)
    ) -> TextDocumentClientCapabilities:  #361 (line in Coconut source)
    _coconut_where_markups_0 = [MarkupKind.PlainText, MarkupKind.Markdown]  #531 (line in Coconut source)


    return _coconut_tail_call_of(TextDocumentClientCapabilities)(  #362 (line in Coconut source)
        synchronization=Just(  #363 (line in Coconut source)
            TextDocumentSyncClientCapabilities(  #364 (line in Coconut source)
                dynamicRegistration=dynamic,  #365 (line in Coconut source)
                willSave=Just(True),  #366 (line in Coconut source)
                willSaveWaitUntil=Just(True),  #367 (line in Coconut source)
                didSave=Just(True))),  #368 (line in Coconut source)
        completion=Just(  #371 (line in Coconut source)
            CompletionClientCapabilities(  #372 (line in Coconut source)
                dynamicRegistration=dynamic,  #373 (line in Coconut source)
                completionItem=Just(  #374 (line in Coconut source)
                    ClientCompletionItemOptions(  #375 (line in Coconut source)
                        snippetSupport=Just(True),  #376 (line in Coconut source)
                        commitCharactersSupport=Just(True),  #377 (line in Coconut source)
                        documentationFormat=since(3, 3, _coconut_where_markups_0),  #378 (line in Coconut source)
                        deprecatedSupport=Just(True),  #379 (line in Coconut source)
                        preselectSupport=since(3, 9, True),  #380 (line in Coconut source)
                        tagSupport=since(3, 15, CompletionItemTagOptions([])),  #381 (line in Coconut source)
                        insertReplaceSupport=since(3, 16, True),  #382 (line in Coconut source)
                        resolveSupport=since(  #383 (line in Coconut source)
                            3,  #384 (line in Coconut source)
                            16,  #385 (line in Coconut source)
                            ClientCompletionItemResolveOptions(  #386 (line in Coconut source)
                                ["documentation", "details"])),  #387 (line in Coconut source)
                        insertTextModeSupport=since(  #390 (line in Coconut source)
                            3, 16, ClientCompletionItemInsertTextModeOptions([])),  #391 (line in Coconut source)
                        labelDetailsSupport=since(3, 17, True))),  #393 (line in Coconut source)
                completionItemKind=since(  #396 (line in Coconut source)
                    3,  #397 (line in Coconut source)
                    4,  #398 (line in Coconut source)
                    ClientCompletionItemOptionsKind(Just(list(CompletionItemKind)))),  #399 (line in Coconut source)
                insertTextMode=since(3, 17, InsertTextMode.AsIs),  #401 (line in Coconut source)
                contextSupport=since(3, 3, True),  #402 (line in Coconut source)
                completionList=since(3, 17, CompletionListCapabilities(Just([]))))),  #403 (line in Coconut source)
        hover=Just(HoverClientCapabilities(dynamic, since(3, 3, _coconut_where_markups_0))),  #406 (line in Coconut source)
        signatureHelp=Just(  #407 (line in Coconut source)
            SignatureHelpClientCapabilities(  #408 (line in Coconut source)
                dynamicRegistration=dynamic,  #409 (line in Coconut source)
                signatureInformation=Just(  #410 (line in Coconut source)
                    ClientSignatureInformationOptions(  #411 (line in Coconut source)
                        documentationFormat=Just(_coconut_where_markups_0),  #412 (line in Coconut source)
                        parameterInformation=Just(  #413 (line in Coconut source)
                            ClientSignatureParameterInformationOptions(Just(True))),  #414 (line in Coconut source)
                        activeParameterSupport=Just(True))),  #416 (line in Coconut source)
                contextSupport=since(3, 16, True))),  #419 (line in Coconut source)
        references=Just(ReferenceClientCapabilities(dynamic)),  #422 (line in Coconut source)
        documentHighlight=Just(DocumentHighlightClientCapabilities(dynamic)),  #423 (line in Coconut source)
        documentSymbol=Just(  #424 (line in Coconut source)
            DocumentSymbolClientCapabilities(  #425 (line in Coconut source)
                dynamicRegistration=dynamic,  #426 (line in Coconut source)
                symbolKind=Just(ClientSymbolKindOptions(Just(_symbol_kinds(since)))),  #427 (line in Coconut source)
                hierarchicalDocumentSymbolSupport=since(3, 10, True),  #428 (line in Coconut source)
                tagSupport=since(3, 16, ClientSymbolTagOptions([SymbolTag.Deprecated,])),  #429 (line in Coconut source)
                labelSupport=since(3, 16, True))),  #430 (line in Coconut source)
        formatting=Just(DocumentFormattingClientCapabilities(dynamic)),  #433 (line in Coconut source)
        rangeFormatting=Just(DocumentRangeFormattingClientCapabilities(dynamic)),  #434 (line in Coconut source)
        onTypeFormatting=Just(DocumentOnTypeFormattingClientCapabilities(dynamic)),  #435 (line in Coconut source)
        declaration=since(3, 14, DeclarationClientCapabilities(dynamic, Just(True))),  #436 (line in Coconut source)
        definition=Just(DefinitionClientCapabilities(dynamic, since(3, 14, True))),  #437 (line in Coconut source)
        typeDefinition=since(  #438 (line in Coconut source)
            3, 6, TypeDefinitionClientCapabilities(dynamic, since(3, 14, True))),  #439 (line in Coconut source)
        implementation=since(  #441 (line in Coconut source)
            3, 6, ImplementationClientCapabilities(dynamic, since(3, 14, True))),  #442 (line in Coconut source)
        codeAction=Just(  #444 (line in Coconut source)
            CodeActionClientCapabilities(  #445 (line in Coconut source)
                dynamicRegistration=dynamic,  #446 (line in Coconut source)
                codeActionLiteralSupport=since(  #447 (line in Coconut source)
                    3,  #448 (line in Coconut source)
                    8,  #449 (line in Coconut source)
                    ClientCodeActionLiteralOptions(  #450 (line in Coconut source)
                        ClientCodeActionKindOptions(list(CodeActionKind)))),  #451 (line in Coconut source)
                isPreferredSupport=since(3, 15, True),  #454 (line in Coconut source)
                disabledSupport=since(3, 16, True),  #455 (line in Coconut source)
                dataSupport=since(3, 16, True),  #456 (line in Coconut source)
                resolveSupport=since(3, 16, ClientCodeActionResolveOptions([])),  #457 (line in Coconut source)
                honorsChangeAnnotations=since(3, 16, True))),  #458 (line in Coconut source)
        codeLens=Just(CodeLensClientCapabilities(dynamic)),  #461 (line in Coconut source)
        documentLink=Just(DocumentLinkClientCapabilities(dynamic, since(3, 15, True))),  #462 (line in Coconut source)
        colorProvider=since(3, 6, DocumentColorClientCapabilities(dynamic)),  #463 (line in Coconut source)
        rename=Just(  #464 (line in Coconut source)
            RenameClientCapabilities(  #465 (line in Coconut source)
                dynamicRegistration=dynamic,  #466 (line in Coconut source)
                prepareSupport=since(3, 12, True),  #467 (line in Coconut source)
                prepareSupportDefaultBehavior=since(  #468 (line in Coconut source)
                    3, 16, PrepareSupportDefaultBehavior.Identifier),  #469 (line in Coconut source)
                honorsChangeAnnotations=since(3, 16, True))),  #471 (line in Coconut source)
        publishDiagnostics=Just(  #474 (line in Coconut source)
            PublishDiagnosticsClientCapabilities(  #475 (line in Coconut source)
                relatedInformation=since(3, 7, True),  #476 (line in Coconut source)
                tagSupport=since(  #477 (line in Coconut source)
                    3,  #478 (line in Coconut source)
                    15,  #479 (line in Coconut source)
                    ClientDiagnosticsTagOptions(  #480 (line in Coconut source)
                        [DiagnosticTag.Unnecessary, DiagnosticTag.Deprecated])),  #481 (line in Coconut source)
                versionSupport=since(3, 15, True),  #484 (line in Coconut source)
                codeDescriptionSupport=since(3, 16, True),  #485 (line in Coconut source)
                dataSupport=since(3, 16, True))),  #486 (line in Coconut source)
        foldingRange=since(  #489 (line in Coconut source)
            3,  #490 (line in Coconut source)
            10,  #491 (line in Coconut source)
            FoldingRangeClientCapabilities(  #492 (line in Coconut source)
                dynamicRegistration=dynamic,  #493 (line in Coconut source)
                foldingRangeKind=since(3, 17, ClientFoldingRangeKindOptions(Just([]))),  #494 (line in Coconut source)
                foldingRange=since(3, 16, ClientFoldingRangeOptions(Just(True))))),  #495 (line in Coconut source)
        selectionRange=since(3, 5, SelectionRangeClientCapabilities(dynamic)),  #498 (line in Coconut source)
        callHierarchy=since(3, 16, CallHierarchyClientCapabilities(dynamic)),  #499 (line in Coconut source)
        semanticTokens=since(  #500 (line in Coconut source)
            3,  #501 (line in Coconut source)
            16,  #502 (line in Coconut source)
            SemanticTokensClientCapabilities(  #503 (line in Coconut source)
                dynamicRegistration=Just(True),  #504 (line in Coconut source)
                requests=ClientSemanticTokensRequestOptions(  #505 (line in Coconut source)
                    range_=Just(True),  #506 (line in Coconut source)
                    full=Just(ClientSemanticTokensRequestFullDelta(Just(True)))),  #507 (line in Coconut source)
                tokenTypes=[kind.value for kind in SemanticTokenTypes],  #509 (line in Coconut source)
                tokenModifiers=[modifier.value for modifier in SemanticTokenModifiers],  #510 (line in Coconut source)
                formats=[TokenFormat.Relative,],  #511 (line in Coconut source)
                overlappingTokenSupport=Just(True),  #512 (line in Coconut source)
                multilineTokenSupport=Just(True),  #513 (line in Coconut source)
                serverCancelSupport=Just(True),  #514 (line in Coconut source)
                augmentsSyntaxTokens=Just(True))),  #515 (line in Coconut source)
        linkedEditingRange=since(3, 16, LinkedEditingRangeClientCapabilities(dynamic)),  #518 (line in Coconut source)
        moniker=since(3, 16, MonikerClientCapabilities(dynamic)),  #519 (line in Coconut source)
        inlayHint=since(  #520 (line in Coconut source)
            3,  #521 (line in Coconut source)
            17,  #522 (line in Coconut source)
            InlayHintClientCapabilities(  #523 (line in Coconut source)
                dynamic, Just(ClientInlayHintResolveOptions([])))),  #524 (line in Coconut source)
        typeHierarchy=since(3, 17, TypeHierarchyClientCapabilities(dynamic)),  #527 (line in Coconut source)
        inlineValue=since(3, 17, InlineValueClientCapabilities(dynamic)),  #528 (line in Coconut source)
        diagnostic=since(3, 17, DiagnosticClientCapabilities(dynamic, Just(True))))  #529 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_document_caps)  #358 (line in Coconut source)


fullLatestClientCaps = fullClientCapsForVersion(LSPVersion(3, 17))  #534 (line in Coconut source)


__all__ = [  #537 (line in Coconut source)
    "clientCapability",  #538 (line in Coconut source)
    "dynamicRegistrationSupported",  #539 (line in Coconut source)
    "fullClientCapsForVersion",  #540 (line in Coconut source)
    "fullClientCapsForVersionAndMethod",  #541 (line in Coconut source)
    "fullLatestClientCaps",  #542 (line in Coconut source)
    "LSPVersion",  #543 (line in Coconut source)
    "serverCapability"]  #544 (line in Coconut source)
