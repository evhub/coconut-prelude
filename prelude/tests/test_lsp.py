#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xab177117

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_lsp.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Language.LSP's server and its test client, each against the other
(most are those of Haskell's lsp-test).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import socket  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import alt  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #16 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #17 (line in Coconut source)
from prelude.Control.Exception import Handler  #18 (line in Coconut source)
from prelude.Control.Retry import constantDelay  #19 (line in Coconut source)
from prelude.Control.Retry import limitRetries  #19 (line in Coconut source)
from prelude.Control.Retry import recovering  #19 (line in Coconut source)
from prelude.Data.Aeson import Value  #20 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #20 (line in Coconut source)
from prelude.Data.Aeson import encode  #20 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #20 (line in Coconut source)
from prelude.Language.LSP.LogAction import noLogging  #21 (line in Coconut source)
from prelude.Language.LSP.Protocol.Capabilities import fullLatestClientCaps  #22 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message")  # NOQA (every kind of message)  #23 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import *  # NOQA (every kind of message)  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every kind of message)  #23 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Types")  # NOQA (every kind of parameters)  #24 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import *  # NOQA (every kind of parameters)  #24 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (every kind of parameters)  #24 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import parsed  #25 (line in Coconut source)
from prelude.Language.LSP.Server import WebsocketConfig  #26 (line in Coconut source)
from prelude.Language.LSP.Server import withWebsocketRunServer  #26 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Test")  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Language.LSP.Test import *  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #28 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #28 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #28 (line in Coconut source)
from prelude.tests.helpers import raised  #29 (line in Coconut source)
from prelude.tests.lsp_helpers import DUMMY  #30 (line in Coconut source)
from prelude.tests.lsp_helpers import in_session  #30 (line in Coconut source)

LOGGING = defaultConfig._replace(messageTimeout=20, ignoreLogNotifications=False)  #32 (line in Coconut source)


@do  #35 (line in Coconut source)
@_coconut_lazy_annotated  #36 (line in Coconut source)
async def _wrong_message() -> Session[T.Any]:  #36 (line in Coconut source)
    await openDoc("simple.hs", LanguageKind.Haskell)  #37 (line in Coconut source)
    return anyRequest  #38 (line in Coconut source)



def test_unexpected_message():  #41 (line in Coconut source)
    exc: T.Any = raised(lambda: in_session(_wrong_message()))  #42 (line in Coconut source)
    assert (isinstance)(exc, UnexpectedMessage)  #43 (line in Coconut source)
    assert exc.expected == "Any request", TYPE_CHECKING or _coconut_assert_msg('exc.expected == "Any request"', 'exc.expected', exc.expected)  #44 (line in Coconut source)
    assert T.cast(T.Any, exc.last).method == SMethod_TextDocumentPublishDiagnostics  #45 (line in Coconut source)
    assert "Here's a warning" in str(exc)  #46 (line in Coconut source)



def test_initialize_response():  #49 (line in Coconut source)
    found = in_session(initializeResponse)  #50 (line in Coconut source)
    assert (isinstance)(found.result, Right)  #51 (line in Coconut source)
    capabilities = found.result.x.capabilities  #52 (line in Coconut source)
    assert capabilities.hoverProvider == Just(HoverOptions(Just(False)))  #53 (line in Coconut source)
    assert capabilities.executeCommandProvider == Just(  #54 (line in Coconut source)
        ExecuteCommandOptions(["doAnEdit", "doAVersionedEdit"], Just(False)))  #55 (line in Coconut source)
    assert capabilities.definitionProvider == nothing, TYPE_CHECKING or _coconut_assert_msg('capabilities.definitionProvider == nothing', 'capabilities.definitionProvider', capabilities.definitionProvider, 'nothing', nothing)  #57 (line in Coconut source)



def test_empty_session():  #60 (line in Coconut source)
    assert in_session(pure(3)) == 3  #61 (line in Coconut source)



@do  #64 (line in Coconut source)
@_coconut_lazy_annotated  #65 (line in Coconut source)
async def _never(seconds: float) -> Session[T.Any]:  #65 (line in Coconut source)
    await openDoc("simple.hs", LanguageKind.Haskell)  #66 (line in Coconut source)
    return withTimeout(  #67 (line in Coconut source)
        seconds, skipManyTill(anyMessage, message(SMethod_WorkspaceApplyEdit)))  #68 (line in Coconut source)



def test_times_out():  #72 (line in Coconut source)
    exc: T.Any = raised(lambda: in_session(_never(0.2), LOGGING))  #73 (line in Coconut source)
    assert (isinstance)(exc, Timeout)  #74 (line in Coconut source)
    assert str(exc).startswith(  #75 (line in Coconut source)
        "Timed out waiting to receive a message from the server.\nLast message received:\n{")  #76 (line in Coconut source)



@do  #80 (line in Coconut source)
@_coconut_lazy_annotated  #81 (line in Coconut source)
async def _in_time() -> Session[T.Any]:  #81 (line in Coconut source)
    doc = await openDoc("simple.hs", LanguageKind.Haskell)  #82 (line in Coconut source)
    await withTimeout(20, skipManyTill(anyMessage, publishDiagnosticsNotification))  #83 (line in Coconut source)
    await withTimeout(20, getDocumentSymbols(doc))  #84 (line in Coconut source)
    # overrides the time that there is for each message, until it's over
    await withTimeout(20, (seqM)(liftIO(threadDelay(300000)), getDocumentSymbols(doc)))  #86 (line in Coconut source)
    return message(SMethod_WorkspaceApplyEdit)  #87 (line in Coconut source)



def test_timeout_in_configuration():  #90 (line in Coconut source)
    assert (isinstance)(raised(  #91 (line in Coconut source)
        lambda: in_session(_in_time(), defaultConfig._replace(messageTimeout=0.5))),  #92 (line in Coconut source)
        Timeout)  #93 (line in Coconut source)



@do  #96 (line in Coconut source)
@_coconut_lazy_annotated  #97 (line in Coconut source)
async def _wrong_response() -> Session[T.Any]:  #97 (line in Coconut source)
    doc = await openDoc("simple.hs", LanguageKind.Haskell)  #98 (line in Coconut source)
    await sendRequest(SMethod_TextDocumentDocumentSymbol, DocumentSymbolParams(doc))  #99 (line in Coconut source)
    await skipMany(anyNotification)  #100 (line in Coconut source)
    return response(SMethod_TextDocumentRename)  #101 (line in Coconut source)



def test_unexpected_messages_say_what_was_expected():  #104 (line in Coconut source)
    first: T.Any = raised(lambda: in_session(publishDiagnosticsNotification, LOGGING))  #105 (line in Coconut source)
    assert (isinstance)(first, UnexpectedMessage)  #106 (line in Coconut source)
    assert first.expected == "Publish diagnostics notification", TYPE_CHECKING or _coconut_assert_msg('first.expected == "Publish diagnostics notification"', 'first.expected', first.expected)  #107 (line in Coconut source)
    assert T.cast(T.Any, first.last).method == SMethod_WindowLogMessage  #108 (line in Coconut source)
    second: T.Any = raised(lambda: in_session(_wrong_response()))  #109 (line in Coconut source)
    assert (isinstance)(second, UnexpectedMessage)  #110 (line in Coconut source)
    assert second.expected == "Response for: SMethod_TextDocumentRename", TYPE_CHECKING or _coconut_assert_msg('second.expected == "Response for: SMethod_TextDocumentRename"', 'second.expected', second.expected)  #111 (line in Coconut source)
    assert T.cast(T.Any, second.last).method == SMethod_TextDocumentDocumentSymbol  #112 (line in Coconut source)



_ask_config = request(CustomMethod("getConfig"), None).__fmap__(  #115 (line in Coconut source)
    lambda found: parsed(int, found.result.x).x)  #116 (line in Coconut source)


@do  #120 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
async def _reconfigured() -> Session[(_coconut.typing.Tuple[int, int])]:  #121 (line in Coconut source)
    await configurationRequest  #122 (line in Coconut source)
    before = await _ask_config  #123 (line in Coconut source)
    await setConfigSection("dummy", 2)  #124 (line in Coconut source)
    await configurationRequest  #125 (line in Coconut source)
    return _ask_config.__fmap__(_coconut_partial((_coconut_comma_op), before))  #126 (line in Coconut source)



def test_configuration():  #129 (line in Coconut source)
    assert in_session(  #130 (line in Coconut source)
        _reconfigured(),  #131 (line in Coconut source)
        defaultConfig._replace(  #132 (line in Coconut source)
            ignoreConfigurationRequests=False, lspConfig=_coconut_frozendict({"dummy": 1}))  #133 (line in Coconut source)
        ) == (1, 2)  #135 (line in Coconut source)



@do  #138 (line in Coconut source)
@_coconut_lazy_annotated  #139 (line in Coconut source)
async def _edited(command: str, versioned: bool) -> Session[T.Any]:  #139 (line in Coconut source)
    doc = await openDoc("Main.hs", LanguageKind.Haskell)  #140 (line in Coconut source)
    before = await getVersionedDoc(doc)  #141 (line in Coconut source)
    await request_(  #142 (line in Coconut source)
        SMethod_WorkspaceExecuteCommand,  #143 (line in Coconut source)
        ExecuteCommandParams(  #144 (line in Coconut source)
            command, arguments=Just([toJSON(before if versioned else doc.uri),])))  #145 (line in Coconut source)
    asked = await skipManyTill(anyMessage, message(SMethod_WorkspaceApplyEdit))  #148 (line in Coconut source)
    told = await skipManyTill(  #149 (line in Coconut source)
        anyMessage, customNotification("custom/textDocument/didChange"))  #150 (line in Coconut source)
    contents = await documentContents(doc)  #152 (line in Coconut source)
    after = await getVersionedDoc(doc)  #153 (line in Coconut source)
    return pure((asked.params.edit, before, parsed(  #154 (line in Coconut source)
        DidChangeTextDocumentParams, told.params  #155 (line in Coconut source)
        ).x, contents, after))  #156 (line in Coconut source)



HOWDY = TextEdit(mkRange(0, 0, 0, 5), "howdy")  #159 (line in Coconut source)


def test_versioned_edit():  #162 (line in Coconut source)
    edit, before, told, contents, after = in_session(_edited("doAVersionedEdit", True))  #163 (line in Coconut source)
    assert edit == WorkspaceEdit(  #164 (line in Coconut source)
        documentChanges=Just([  #165 (line in Coconut source)
                TextDocumentEdit(  #167 (line in Coconut source)
                    OptionalVersionedTextDocumentIdentifier(before.uri, before.version),  #168 (line in Coconut source)
                    [HOWDY,]),]))  #169 (line in Coconut source)
    assert contents == "howdy:: IO Int\nmain = return (42)\n", TYPE_CHECKING or _coconut_assert_msg('contents == "howdy:: IO Int\\nmain = return (42)\\n"', 'contents', contents)  #174 (line in Coconut source)
    assert after.version == before.version + 1  #175 (line in Coconut source)
    assert told.textDocument == after, TYPE_CHECKING or _coconut_assert_msg('told.textDocument == after', 'told.textDocument', told.textDocument, 'after', after)  #176 (line in Coconut source)



def test_edit():  #179 (line in Coconut source)
    edit, before, told, contents, after = in_session(_edited("doAnEdit", False))  #180 (line in Coconut source)
    assert edit == WorkspaceEdit(changes=Just(_coconut_frozendict({before.uri: [HOWDY,]})))  #181 (line in Coconut source)
    assert contents == "howdy:: IO Int\nmain = return (42)\n", TYPE_CHECKING or _coconut_assert_msg('contents == "howdy:: IO Int\\nmain = return (42)\\n"', 'contents', contents)  #182 (line in Coconut source)
    assert told.textDocument == after, TYPE_CHECKING or _coconut_assert_msg('told.textDocument == after', 'told.textDocument', told.textDocument, 'after', after)  #183 (line in Coconut source)



@do  #186 (line in Coconut source)
@_coconut_lazy_annotated  #187 (line in Coconut source)
async def _document_edit() -> Session[str]:  #187 (line in Coconut source)
    doc = await openDoc("Main.hs", LanguageKind.Haskell)  #188 (line in Coconut source)
    await request_(  #189 (line in Coconut source)
        SMethod_WorkspaceExecuteCommand,  #190 (line in Coconut source)
        ExecuteCommandParams("doAnEdit", arguments=Just([toJSON(doc.uri),])))  #191 (line in Coconut source)
    return skipManyTill(anyNotification, getDocumentEdit(doc))  #193 (line in Coconut source)



def test_get_document_edit():  #196 (line in Coconut source)
    assert in_session(_document_edit()) == "howdy:: IO Int\nmain = return (42)\n"  #197 (line in Coconut source)



@do  #200 (line in Coconut source)
@_coconut_lazy_annotated  #201 (line in Coconut source)
async def _code_actions() -> Session[T.Any]:  #201 (line in Coconut source)
    doc = await openDoc("Main.hs", LanguageKind.Haskell)  #202 (line in Coconut source)
    found = await waitForDiagnosticsSource("dummy-server")  #203 (line in Coconut source)
    here = await getCodeActions(doc, mkRange(0, 0, 0, 2))  #204 (line in Coconut source)
    elsewhere = await getCodeActions(doc, mkRange(1, 14, 1, 18))  #205 (line in Coconut source)
    everywhere = await getAllCodeActions(doc)  #206 (line in Coconut source)
    return pure((found, here, elsewhere, everywhere))  #207 (line in Coconut source)



def test_diagnostics_and_code_actions():  #210 (line in Coconut source)
    found, here, elsewhere, everywhere = in_session(_code_actions())  #211 (line in Coconut source)
    assert [(d.severity, d.source) for d in found] == [  #212 (line in Coconut source)
        (Just(DiagnosticSeverity.Warning), Just("dummy-server")),]  #213 (line in Coconut source)
    assert [action.title for action in here] == ["Delete this",]  #215 (line in Coconut source)
    assert elsewhere == []  #216 (line in Coconut source)
    assert [action.command.x.command for action in everywhere] == ["deleteThis",]  #217 (line in Coconut source)



@do  #220 (line in Coconut source)
@_coconut_lazy_annotated  #221 (line in Coconut source)
async def _applied(edit: TextEdit) -> Session[T.Any]:  #221 (line in Coconut source)
    doc = await openDoc("simple.hs", LanguageKind.Haskell)  #222 (line in Coconut source)
    before = await getVersionedDoc(doc)  #223 (line in Coconut source)
    after = await applyEdit(doc, edit)  #224 (line in Coconut source)
    return documentContents(doc).__fmap__(  #225 (line in Coconut source)
        lambda contents: (before.version, after.version, contents))  #226 (line in Coconut source)



def test_apply_edit():  #230 (line in Coconut source)
    old, new, contents = in_session(_applied(TextEdit(mkRange(0, 0, 0, 2), "foo")))  #231 (line in Coconut source)
    assert new == old + 1  #232 (line in Coconut source)
    assert contents.startswith("foodule")  #233 (line in Coconut source)



@do  #236 (line in Coconut source)
@_coconut_lazy_annotated  #237 (line in Coconut source)
async def _asked() -> Session[T.Any]:  #237 (line in Coconut source)
    doc = await openDoc("simple.hs", LanguageKind.Haskell)  #238 (line in Coconut source)
    symbols = await getDocumentSymbols(doc)  #239 (line in Coconut source)
    completions = await getCompletions(doc, Position(5, 5))  #240 (line in Coconut source)
    hover = await getHover(doc, Position(45, 9))  #241 (line in Coconut source)
    signature = await getSignatureHelp(doc, Position(22, 32))  #242 (line in Coconut source)
    tokens = await getSemanticTokens(doc)  #243 (line in Coconut source)
    hints = await getInlayHints(doc, mkRange(1, 2, 3, 4))  #244 (line in Coconut source)
    resolved = await getAndResolveInlayHints(doc, mkRange(1, 2, 3, 4))  #245 (line in Coconut source)
    return pure((symbols, completions, hover, signature, tokens, hints, resolved))  #246 (line in Coconut source)



def test_requests():  #249 (line in Coconut source)
    symbols, completions, hover, signature, tokens, hints, resolved = in_session(  #250 (line in Coconut source)
        _asked())  #251 (line in Coconut source)
    assert symbols == Right([  #253 (line in Coconut source)
            DocumentSymbol(  #255 (line in Coconut source)
                "foo", SymbolKind.Object, mkRange(0, 0, 3, 6), mkRange(0, 0, 3, 6)),])  #256 (line in Coconut source)
    assert completions == [CompletionItem("foo"),]  #260 (line in Coconut source)
    assert hover == Hover(mkPlainText("hello"))  #261 (line in Coconut source)
    assert signature == SignatureHelp([])  #262 (line in Coconut source)
    assert tokens.data == [0, 1, 2, 1, 0]  #263 (line in Coconut source)
    assert [hint.label for hint in hints] == [":: Text",]  #264 (line in Coconut source)
    assert [hint.tooltip for hint in resolved] == [Just("start at 1,2"),]  #265 (line in Coconut source)



@do  #268 (line in Coconut source)
@_coconut_lazy_annotated  #269 (line in Coconut source)
async def _closed() -> Session[str]:  #269 (line in Coconut source)
    doc = await openDoc("simple.hs", LanguageKind.Haskell)  #270 (line in Coconut source)
    await closeDoc(doc)  #271 (line in Coconut source)
    return documentContents(doc)  #272 (line in Coconut source)



def test_closed_document():  #275 (line in Coconut source)
    assert "isn't open" in str(raised(lambda: in_session(_closed())))  #276 (line in Coconut source)



@_coconut_tco  #279 (line in Coconut source)
def _if_diagnostics(found: T.Any) -> T.Any:  #279 (line in Coconut source)
    if ((isinstance)(found, FromServerMess)  #281 (line in Coconut source)
        and found.method == SMethod_TextDocumentPublishDiagnostics):  #282 (line in Coconut source)
        return _coconut_tail_call_of(Just)("matched")  #280 (line in Coconut source)
    return nothing  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if_diagnostics)  #279 (line in Coconut source)


def test_alternatives():  #286 (line in Coconut source)
    assert in_session(  #287 (line in Coconut source)
        (alt)(  #289 (line in Coconut source)
        satisfyMaybe(_if_diagnostics),  #288 (line in Coconut source)
        ((seqM)(message(SMethod_WindowLogMessage), pure("no match")))),  #289 (line in Coconut source)
        LOGGING  #290 (line in Coconut source)
        ) == "no match"  #291 (line in Coconut source)



def test_ignoring_logs():  #294 (line in Coconut source)
    found = in_session(  #295 (line in Coconut source)
        (seqM)(  #297 (line in Coconut source)
        openDoc("simple.hs", LanguageKind.Haskell),  #296 (line in Coconut source)
        publishDiagnosticsNotification))  #297 (line in Coconut source)
    assert [d.message for d in found.params.diagnostics] == ["Here's a warning",]  #299 (line in Coconut source)



@do  #302 (line in Coconut source)
@_coconut_lazy_annotated  #303 (line in Coconut source)
async def _registered(suffix: str) -> Session[T.Any]:  #303 (line in Coconut source)
    await loggingNotification  #304 (line in Coconut source)
    await createDoc(f".register{suffix}", LanguageKind.Haskell, "")  #305 (line in Coconut source)
    await setIgnoringRegistrationRequests(False)  #306 (line in Coconut source)
    await message(SMethod_ClientRegisterCapability)  #307 (line in Coconut source)
    doc = await createDoc("Foo.watch", LanguageKind.Haskell, "")  #308 (line in Coconut source)
    told = await message(SMethod_WindowLogMessage)  #309 (line in Coconut source)
    registered = await getRegisteredCapabilities  #310 (line in Coconut source)
    await createDoc(f".unregister{suffix}", LanguageKind.Haskell, "")  #311 (line in Coconut source)
    await message(SMethod_ClientUnregisterCapability)  #312 (line in Coconut source)
    await createDoc("Bar.watch", LanguageKind.Haskell, "")  #313 (line in Coconut source)
    await sendRequest(SMethod_TextDocumentHover, HoverParams(doc, Position(0, 0)))  #314 (line in Coconut source)
    await anyResponse  #315 (line in Coconut source)
    left = await getRegisteredCapabilities  #316 (line in Coconut source)
    return pure((told.params.message, registered, left))  #317 (line in Coconut source)



@pytest.mark.parametrize("suffix", ["", ".abs"])  #320 (line in Coconut source)
@_coconut_lazy_annotated  #321 (line in Coconut source)
def test_dynamic_capabilities(suffix: str):  #321 (line in Coconut source)
    told, registered, left = in_session(_registered(suffix), LOGGING)  #322 (line in Coconut source)
    assert told == "got workspace/didChangeWatchedFiles", TYPE_CHECKING or _coconut_assert_msg('told == "got workspace/didChangeWatchedFiles"', 'told', told)  #323 (line in Coconut source)
    watching = [  #324 (line in Coconut source)
        r.registerOptions.x.watchers  #325 (line in Coconut source)
        for r in registered  #326 (line in Coconut source)
        if r.method == SMethod_WorkspaceDidChangeWatchedFiles]  #327 (line in Coconut source)
    assert len(watching) == 1  #329 (line in Coconut source)
    assert watching[0][0].kind == Just(WatchKind.Create)  #330 (line in Coconut source)
    assert watching[0][0].globPattern.endswith("*.watch")  #331 (line in Coconut source)
    assert [r.method for r in left] == [SMethod_WorkspaceDidChangeConfiguration,]  #332 (line in Coconut source)



ITEM = CallHierarchyItem(  #335 (line in Coconut source)
    "foo", SymbolKind.Function, Uri(""), mkRange(1, 2, 3, 4), mkRange(1, 2, 3, 4))  #336 (line in Coconut source)


@do  #340 (line in Coconut source)
@_coconut_lazy_annotated  #341 (line in Coconut source)
async def _calls() -> Session[T.Any]:  #341 (line in Coconut source)
    nowhere = TextDocumentIdentifier(Uri(""))  #342 (line in Coconut source)
    here = await prepareCallHierarchy(  #343 (line in Coconut source)
        CallHierarchyPrepareParams(nowhere, Position(1, 0)))  #344 (line in Coconut source)
    missing = await prepareCallHierarchy(  #346 (line in Coconut source)
        CallHierarchyPrepareParams(nowhere, Position(0, 0)))  #347 (line in Coconut source)
    incoming = await incomingCalls(CallHierarchyIncomingCallsParams(ITEM))  #349 (line in Coconut source)
    outgoing = await outgoingCalls(CallHierarchyOutgoingCallsParams(ITEM))  #350 (line in Coconut source)
    return pure((here, missing, incoming, outgoing))  #351 (line in Coconut source)



def test_call_hierarchy():  #354 (line in Coconut source)
    here, missing, incoming, outgoing = in_session(_calls())  #355 (line in Coconut source)
    assert [item.range_ for item in here] == [mkRange(2, 3, 4, 5),]  #356 (line in Coconut source)
    assert missing == []  #357 (line in Coconut source)
    assert [call_.fromRanges for call_ in incoming] == [[mkRange(2, 3, 4, 5),],]  #358 (line in Coconut source)
    assert [call_.fromRanges for call_ in outgoing] == [[mkRange(4, 5, 2, 3),],]  #359 (line in Coconut source)



@_coconut_tco  #362 (line in Coconut source)
def _over_websocket(port: int) -> IO[T.Any]:  #362 (line in Coconut source)
    """What a server says to initialize, as a message of a WebSocket."""  #363 (line in Coconut source)
    _coconut_where_caps_0 = fullLatestClientCaps  #378 (line in Coconut source)


    return _coconut_tail_call_of(runClient)(  #364 (line in Coconut source)
        "127.0.0.1",  #365 (line in Coconut source)
        port,  #366 (line in Coconut source)
        "/",  #367 (line in Coconut source)
        lambda conn:  #368 (line in Coconut source)
        (seqM)(  #376 (line in Coconut source)
        sendTextData(  #368 (line in Coconut source)
            conn,  #369 (line in Coconut source)
            encode(  #370 (line in Coconut source)
                TRequestMessage(  #371 (line in Coconut source)
                    1, SMethod_Initialize, InitializeParams(None, None, _coconut_where_caps_0)))),  #372 (line in Coconut source)
        receiveData(str, conn)))  #376 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over_websocket)  #362 (line in Coconut source)


def test_websocket():  #381 (line in Coconut source)
    with socket.create_server(("127.0.0.1", 0)) as free_port:  #382 (line in Coconut source)
        port = free_port.getsockname()[1]  #383 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #384 (line in Coconut source)
        if TYPE_CHECKING:  #384 (line in Coconut source)
            _server = _coconut.typing.cast(_coconut.typing.Any, None)  #392 (line in Coconut source)
        else:  #384 (line in Coconut source)
            try: _server = _coconut_lambda_locals_0['_server'] if '_server' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #384 (line in Coconut source)
            except _coconut.NameError: pass  #384 (line in Coconut source)
        @_coconut_tco  #384 (line in Coconut source)
        def _coconut_lambda_0(_exc: ConnectionError):  #394 (line in Coconut source)
            return _coconut_tail_call_of(pure)(True)  #394 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #384 (line in Coconut source)
                    lambda: {"ConnectionError": lambda: ConnectionError})  #394 (line in Coconut source)




        return _coconut_lambda_0  #384 (line in Coconut source)
    answer = unIO(  #384 (line in Coconut source)
        withAsync(  #385 (line in Coconut source)
            withWebsocketRunServer(  #386 (line in Coconut source)
                WebsocketConfig("127.0.0.1", port),  #387 (line in Coconut source)
                lambda run: run(DUMMY),  #388 (line in Coconut source)
                noLogging,  #389 (line in Coconut source)
                noLogging),  #390 (line in Coconut source)
            lambda _server: recovering((_coconut_op_U3c_U3e)(  #392 (line in Coconut source)
                constantDelay(20000), limitRetries(200)),  #393 (line in Coconut source)
                [const(Handler(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #394 (line in Coconut source)
            (lambda: (lambda: _server, ))))),],  #392 (line in Coconut source)
                lambda _status: _over_websocket(port))))  #395 (line in Coconut source)
    found: T.Any = eitherDecode(Value, answer).__bind__(  #399 (line in Coconut source)
        _coconut_partial(parseResponse, SMethod_Initialize))  #400 (line in Coconut source)
    assert (isinstance)(found.x.result.x.capabilities.hoverProvider, Just)  #402 (line in Coconut source)
