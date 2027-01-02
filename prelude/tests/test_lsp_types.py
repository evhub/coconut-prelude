#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8825cf6d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_lsp_types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Language.LSP's types, virtual files, and diagnostics (most are those
of Haskell's lsp-types and lsp).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.base.operators import _coconut_op_U3c_U3e  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.Aeson import Null  #12 (line in Coconut source)
from prelude.Data.Aeson import Value  #12 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #12 (line in Coconut source)
from prelude.Data.Aeson import encode  #12 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #12 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #13 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import StoreItem  #14 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import flushBySource  #14 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import getDiagnosticParamsFor  #14 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import partitionBySource  #14 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import updateDiagnostics  #14 (line in Coconut source)
from prelude.Language.LSP.Protocol.Capabilities import LSPVersion  #21 (line in Coconut source)
from prelude.Language.LSP.Protocol.Capabilities import dynamicRegistrationSupported  #21 (line in Coconut source)
from prelude.Language.LSP.Protocol.Capabilities import fullClientCapsForVersion  #21 (line in Coconut source)
from prelude.Language.LSP.Protocol.Capabilities import fullLatestClientCaps  #21 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message")  # NOQA (every kind of message)  #27 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import *  # NOQA (every kind of message)  #27 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every kind of message)  #27 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Types")  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import *  # NOQA (all of it is tested)  #28 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import parsed  #29 (line in Coconut source)
from prelude.Language.LSP.VFS import CodePointPosition  #30 (line in Coconut source)
from prelude.Language.LSP.VFS import VirtualFile  #30 (line in Coconut source)
from prelude.Language.LSP.VFS import applyChange  #30 (line in Coconut source)
from prelude.Language.LSP.VFS import applyChanges  #30 (line in Coconut source)
from prelude.Language.LSP.VFS import codePointPositionToPosition  #30 (line in Coconut source)
from prelude.Language.LSP.VFS import positionToCodePointPosition  #30 (line in Coconut source)
from prelude.Network.URI import URI  #38 (line in Coconut source)
from prelude.Network.URI import URIAuth  #38 (line in Coconut source)
from prelude.Network.URI import parseURI  #38 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #39 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #39 (line in Coconut source)
from prelude.Test.QuickCheck import arbitraryUnicodeChar  #39 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #39 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #39 (line in Coconut source)
from prelude.Test.QuickCheck import listOf1  #39 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #39 (line in Coconut source)
from prelude.Test.QuickCheck import suchThat  #39 (line in Coconut source)
from prelude.tests.helpers import native  #49 (line in Coconut source)

WINDOWS = "mingw32"  #51 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def read(tp: T.Any, json: str) -> T.Any:  #54 (line in Coconut source)
    return _coconut_tail_call_of(eitherDecode(Value, json).__bind__)(_coconut_partial(parsed, tp))  #54 (line in Coconut source)


# JSON

if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #54 (line in Coconut source)


FILTERS = [TextDocumentFilterLanguage("haskell"),]  #59 (line in Coconut source)


@pytest.mark.parametrize(  #62 (line in Coconut source)
    "x", [  #63 (line in Coconut source)
        mkMarkdown("# hi"),  #65 (line in Coconut source)
        TextDocumentContentChangePartial(mkRange(1, 2, 3, 4), "new"),  #66 (line in Coconut source)
        TextDocumentContentChangeWholeDocument("new"),  #67 (line in Coconut source)
        DidChangeWatchedFilesRegistrationOptions([  #68 (line in Coconut source)
                FileSystemWatcher("**/*.hs", Just(WatchKind.Change)),  #70 (line in Coconut source)
                FileSystemWatcher(RelativePattern(Uri("file:///a"), "*.hs"))]),  #71 (line in Coconut source)
        Registration("1", "textDocument/hover", Just(toJSON([1, 2]))),  #74 (line in Coconut source)
        Hover(mkPlainText("hi"), Just(mkRange(0, 0, 0, 1))),  #75 (line in Coconut source)
        WorkspaceEdit(Just(_coconut_frozendict({Uri("file:///a"): [TextEdit(mkRange(0, 0, 0, 1), "x"),]}))),  #76 (line in Coconut source)
        CompletionItem("x", kind=Just(CompletionItemKind.Method), data=Just(toJSON(3))),  #77 (line in Coconut source)
        fullLatestClientCaps,  #78 (line in Coconut source)
        fullClientCapsForVersion(LSPVersion(3, 9))])  #79 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
def test_json_round_trip(x: T.Any):  #82 (line in Coconut source)
    assert parsed(type(x), toJSON(x)) == Right(x)  #83 (line in Coconut source)



def test_null_is_kept_where_anything_goes():  #86 (line in Coconut source)
    assert read(  #87 (line in Coconut source)
        CompletionList,  #88 (line in Coconut source)
        '{"isIncomplete": true, "itemDefaults": {"data": null}, "items": []}'  #89 (line in Coconut source)
        ) == Right(CompletionList(True, [], Just(CompletionItemDefaults(data=Just(Null())))))  #90 (line in Coconut source)



def test_folding_range_options():  #93 (line in Coconut source)
    options = FoldingRangeRegistrationOptions  #94 (line in Coconut source)
    assert read(options, '{"id": "abc123", "documentSelector": null}') == Right(  #95 (line in Coconut source)
        options(None, id_=Just("abc123")))  #96 (line in Coconut source)
    assert read(  #98 (line in Coconut source)
        options, '{"id": "foo", "documentSelector": [{"language": "haskell"}]}'  #99 (line in Coconut source)
        ) == Right(options(FILTERS, id_=Just("foo")))  #100 (line in Coconut source)
    assert encode(toJSON(options(None, id_=Just("foo")))) == (  #101 (line in Coconut source)
        b'{"documentSelector":null,"id":"foo"}')  #102 (line in Coconut source)



def test_server_capabilities():  #106 (line in Coconut source)
    found = read(  #107 (line in Coconut source)
        ServerCapabilities,  #108 (line in Coconut source)
        '{"hoverProvider": true, "colorProvider":'  #109 (line in Coconut source)
        + ' {"id": "abc123", "documentSelector": [{"language": "haskell"}]}}'  #110 (line in Coconut source)
        ).x  #111 (line in Coconut source)
    assert found.hoverProvider == Just(True)  #112 (line in Coconut source)
    assert found.colorProvider == Just(  #113 (line in Coconut source)
        DocumentColorRegistrationOptions(FILTERS, id_=Just("abc123")))  #114 (line in Coconut source)



def test_registration_with_empty_options():  #118 (line in Coconut source)
    found = read(  #119 (line in Coconut source)
        RegistrationParams,  #120 (line in Coconut source)
        '{"registrations": [{"registerOptions": {}, "id": "4a",'  #121 (line in Coconut source)
        + ' "method": "workspace/didChangeConfiguration"}]}'  #122 (line in Coconut source)
        ).x  #123 (line in Coconut source)
    assert found.registrations == [  #124 (line in Coconut source)
        toUntypedRegistration(  #125 (line in Coconut source)
            TRegistration(  #126 (line in Coconut source)
                "4a",  #127 (line in Coconut source)
                SMethod_WorkspaceDidChangeConfiguration,  #128 (line in Coconut source)
                Just(DidChangeConfigurationRegistrationOptions()))),]  #129 (line in Coconut source)
    assert toSomeRegistration(found.registrations[0]) == Just(  #133 (line in Coconut source)
        TRegistration(  #134 (line in Coconut source)
            "4a",  #135 (line in Coconut source)
            SMethod_WorkspaceDidChangeConfiguration,  #136 (line in Coconut source)
            Just(DidChangeConfigurationRegistrationOptions())))  #137 (line in Coconut source)


# Messages



@_coconut_tco  #145 (line in Coconut source)
def _message(m: T.Any, json: str) -> T.Any:  #145 (line in Coconut source)
    return _coconut_tail_call_of(eitherDecode(Value, json).__bind__)(_coconut_partial(parseMessage, m))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #145 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _response(m: T.Any, json: str) -> T.Any:  #149 (line in Coconut source)
    return _coconut_tail_call_of(eitherDecode(Value, json).__bind__)(_coconut_partial(parseResponse, m))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response)  #149 (line in Coconut source)


def test_messages_without_parameters():  #153 (line in Coconut source)
    shutdown = Right(TRequestMessage(15, SMethod_Shutdown, None))  #154 (line in Coconut source)
    assert _message(  #155 (line in Coconut source)
        SMethod_Shutdown, '{"jsonrpc": "2.0", "id": 15, "method": "shutdown"}'  #156 (line in Coconut source)
        ) == shutdown  #157 (line in Coconut source)
    assert _message(  #158 (line in Coconut source)
        SMethod_Shutdown,  #159 (line in Coconut source)
        '{"jsonrpc": "2.0", "id": 15, "method": "shutdown", "params": null}'  #160 (line in Coconut source)
        ) == shutdown  #161 (line in Coconut source)
    assert _message(  #162 (line in Coconut source)
        SMethod_Exit, '{"jsonrpc": "2.0", "method": "exit"}'  #163 (line in Coconut source)
        ) == Right(TNotificationMessage(SMethod_Exit, None))  #164 (line in Coconut source)



def test_responses():  #167 (line in Coconut source)
    assert _response(  #168 (line in Coconut source)
        SMethod_TextDocumentCompletion,  #169 (line in Coconut source)
        '{"jsonrpc":"2.0","result":[{"label":"raisebox"}],"id":1}'  #170 (line in Coconut source)
        ).x.result == Right([CompletionItem("raisebox"),])  #171 (line in Coconut source)
    assert _response(  #172 (line in Coconut source)
        CustomMethod("hello"),  #173 (line in Coconut source)
        '{"id": 123, "error": {"code": -32700, "message": "oh no", "data": null}}'  #174 (line in Coconut source)
        ).x.result == Left(TResponseError(ErrorCodes.ParseError, "oh no", Just(Null())))  #175 (line in Coconut source)
    assert _response(  #176 (line in Coconut source)
        SMethod_WorkspaceExecuteCommand, '{"id": 123, "result": null}'  #177 (line in Coconut source)
        ).x.result == Right(Null())  #178 (line in Coconut source)



def test_responses_have_a_result_or_an_error():  #181 (line in Coconut source)
    assert _response(SMethod_Initialize, '{"jsonrpc":"2.0","id":1}') == Left(  #182 (line in Coconut source)
        "both error and result cannot be Nothing")  #183 (line in Coconut source)
    assert "both error and result cannot be present" in _response(  #185 (line in Coconut source)
        SMethod_Initialize,  #186 (line in Coconut source)
        '{"id": 1, "result": {"capabilities": {}},'  #187 (line in Coconut source)
        + ' "error": {"code": -32700, "message": "", "data": {"retry": false}}}'  #188 (line in Coconut source)
        ).x  #189 (line in Coconut source)



@pytest.mark.parametrize(  #192 (line in Coconut source)
    "name", [  #193 (line in Coconut source)
        "initialize",  #195 (line in Coconut source)
        "exit",  #196 (line in Coconut source)
        "$/cancelRequest",  #197 (line in Coconut source)
        "workspace/didChangeConfiguration",  #198 (line in Coconut source)
        "textDocument/willSaveWaitUntil",  #199 (line in Coconut source)
        "completionItem/resolve",  #200 (line in Coconut source)
        "callHierarchy/incomingCalls",  #201 (line in Coconut source)
        "textDocument/semanticTokens/full/delta",  #202 (line in Coconut source)
        "window/showMessage",  #203 (line in Coconut source)
        "telemetry/event",  #204 (line in Coconut source)
        "workspace/applyEdit"])  #205 (line in Coconut source)
@_coconut_lazy_annotated  #208 (line in Coconut source)
def test_method_names(name: str):  #208 (line in Coconut source)
    method = methodNamed(name)  #209 (line in Coconut source)
    assert not (isinstance)(method, CustomMethod)  #210 (line in Coconut source)
    assert method.method == name, TYPE_CHECKING or _coconut_assert_msg('method.method == name', 'method.method', method.method, 'name', name)  #211 (line in Coconut source)



def test_custom_methods():  #214 (line in Coconut source)
    assert methodNamed("my/method") == CustomMethod("my/method")  #215 (line in Coconut source)
    assert repr(SMethod_TextDocumentHover) == "SMethod_TextDocumentHover"  #216 (line in Coconut source)


# Places



def test_is_subrange_of():  #222 (line in Coconut source)
    assert isSubrangeOf(mkRange(1, 2, 1, 5), mkRange(1, 1, 1, 6))  #223 (line in Coconut source)
    assert isSubrangeOf(mkRange(1, 2, 1, 5), mkRange(1, 2, 1, 5))  #224 (line in Coconut source)
    assert not isSubrangeOf(mkRange(1, 1, 1, 5), mkRange(1, 2, 1, 5))  #225 (line in Coconut source)



@pytest.mark.parametrize(  #228 (line in Coconut source)
    "line, char, within, expected", [  #229 (line in Coconut source)
        (1, 10, mkRange(1, 1, 1, 3), False),  #231 (line in Coconut source)
        (1, 0, mkRange(1, 1, 1, 6), False),  #232 (line in Coconut source)
        (1, 5, mkRange(1, 1, 1, 6), True),  #233 (line in Coconut source)
        (1, 5, mkRange(1, 1, 1, 5), False),  #234 (line in Coconut source)
        (3, 5, mkRange(1, 1, 5, 6), True),  #235 (line in Coconut source)
        (3, 5, mkRange(3, 6, 4, 10), False),  #236 (line in Coconut source)
        (4, 10, mkRange(3, 6, 4, 10), False)])  #237 (line in Coconut source)
@_coconut_lazy_annotated  #240 (line in Coconut source)
def test_position_in_range(line: int, char: int, within: Range, expected: bool):  #240 (line in Coconut source)
    assert positionInRange(Position(line, char), within) == expected  #241 (line in Coconut source)



@pytest.mark.parametrize(  #244 (line in Coconut source)
    "where_, new, expected", [  #245 (line in Coconut source)
        (mkRange(1, 2, 1, 2), "foo", "lorem\nipfoosum\ndolor"),  #247 (line in Coconut source)
        (mkRange(0, 2, 1, 2), "", "losum\ndolor"),  #248 (line in Coconut source)
        (mkRange(1, 0, 2, 0), "slorem", "lorem\nsloremdolor"),  #249 (line in Coconut source)
        (mkRange(3, 2, 3, 2), "foo", "lorem\nipsum\ndolorfoo")])  #250 (line in Coconut source)
@_coconut_lazy_annotated  #253 (line in Coconut source)
def test_apply_text_edit(where_: Range, new: str, expected: str):  #253 (line in Coconut source)
    assert applyTextEdit(TextEdit(where_, new), "lorem\nipsum\ndolor") == expected  #254 (line in Coconut source)



def test_edit_text_edit():  #257 (line in Coconut source)
    assert editTextEdit(  #258 (line in Coconut source)
        TextEdit(mkRange(1, 1, 2, 2), "hello\nworld"),  #259 (line in Coconut source)
        TextEdit(mkRange(0, 3, 1, 3), "ios\ngo")  #260 (line in Coconut source)
        ) == TextEdit(mkRange(1, 1, 2, 2), "helios\ngold")  #261 (line in Coconut source)



def test_markup_content():  #264 (line in Coconut source)
    code = mkMarkdownCodeBlock("haskell", "foo :: Int")  #265 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(mkPlainText("string1\n"), mkPlainText("string2\n")) == mkPlainText(  #266 (line in Coconut source)
        "string1\nstring2\n")  #267 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(code, mkPlainText("string2\nstring3\n")) == mkMarkdown(  #269 (line in Coconut source)
        "\n```haskell\nfoo :: Int\n```\nstring2  \nstring3  \n")  #270 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(mkPlainText("string2\n"), code) == mkMarkdown(  #272 (line in Coconut source)
        "string2  \n\n```haskell\nfoo :: Int\n```\n")  #273 (line in Coconut source)


# Semantic tokens


KINDS = SemanticTokenTypes  #279 (line in Coconut source)
MODIFIERS = [SemanticTokenModifiers.Abstract, SemanticTokenModifiers.Static]  #280 (line in Coconut source)
LEGEND = SemanticTokensLegend(  #281 (line in Coconut source)
    [KINDS.Property, KINDS.Type, KINDS.Class], MODIFIERS)  #282 (line in Coconut source)


def _example(first: int, second: int) -> _coconut.typing.Sequence[SemanticTokenAbsolute]:  #286 (line in Coconut source)
    return [SemanticTokenAbsolute(first, 5, 3, KINDS.Property, MODIFIERS),  #287 (line in Coconut source)
        SemanticTokenAbsolute(first, 10, 4, KINDS.Type, []),  #288 (line in Coconut source)
        SemanticTokenAbsolute(second, 2, 7, KINDS.Class, [])]  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_example)  #286 (line in Coconut source)


@pytest.mark.parametrize(  #293 (line in Coconut source)
    "tokens, encoded_", [  #294 (line in Coconut source)
        (_example(2, 5), [2, 5, 3, 0, 3, 0, 5, 4, 1, 0, 3, 2, 7, 2, 0]),  #296 (line in Coconut source)
        (_example(3, 6), [3, 5, 3, 0, 3, 0, 5, 4, 1, 0, 3, 2, 7, 2, 0])])  #297 (line in Coconut source)
@_coconut_lazy_annotated  #300 (line in Coconut source)
def test_semantic_tokens(tokens: _coconut.typing.Sequence[SemanticTokenAbsolute], encoded_: _coconut.typing.Sequence[int]):  #300 (line in Coconut source)
    relative = relativizeTokens(tokens)  #301 (line in Coconut source)
    assert absolutizeTokens(relative) == tokens  #302 (line in Coconut source)
    assert encodeTokens(LEGEND, relative) == Right(encoded_)  #303 (line in Coconut source)



def test_many_semantic_tokens():  #306 (line in Coconut source)
    tokens = [  #307 (line in Coconut source)
        SemanticTokenAbsolute(i, 1, 1, KINDS.Type, MODIFIERS) for i in range(20000)]  #308 (line in Coconut source)
    relative = relativizeTokens(tokens)  #310 (line in Coconut source)
    assert {token.deltaLine for token in relative[1:]} == {1}  #311 (line in Coconut source)
    assert len(encodeTokens(LEGEND, relative).x) == 100000  #312 (line in Coconut source)



@pytest.mark.parametrize(  #315 (line in Coconut source)
    "old, new, edits", [  #316 (line in Coconut source)
        ([1, 2, 3], [1, 4, 5, 3], [Edit(1, 1, [4, 5]),]),  #318 (line in Coconut source)
        ([1, 2, 3], [1, 2, 4, 5], [Edit(2, 1, [4, 5]),]),  #319 (line in Coconut source)
        ([1, 2, 3], [4, 5, 2, 3], [Edit(0, 1, [4, 5]),]),  #320 (line in Coconut source)
        ([1, 2, 3], [1, 3, 4, 3], [Edit(1, 1, []), Edit(3, 0, [4, 3])]),  #321 (line in Coconut source)
        ([1, 2, 3, 4, 5], [1, 7, 7, 7, 7, 7, 5], [Edit(1, 3, [7, 7, 7, 7, 7]),]),  #322 (line in Coconut source)
        ([1, 2, 3, 4, 5], [1, 6, 3, 7, 7, 5], [Edit(1, 1, [6,]), Edit(3, 1, [7, 7])])])  #323 (line in Coconut source)
@_coconut_lazy_annotated  #326 (line in Coconut source)
def test_compute_edits(old: _coconut.typing.Sequence[int], new: _coconut.typing.Sequence[int], edits: _coconut.typing.Sequence[Edit[int]]):  #326 (line in Coconut source)
    assert computeEdits(old, new) == edits  #327 (line in Coconut source)


# URIs and paths



@pytest.mark.parametrize(  #333 (line in Coconut source)
    "system, path, uri", [  #334 (line in Coconut source)
        ("posix", "/home/myself/example.hs", "file:///home/myself/example.hs"),  #336 (line in Coconut source)
        ("posix", "myself/example.hs", "file://myself/example.hs"),  #337 (line in Coconut source)
        ("posix", "./Functional.hs", "file://./Functional.hs"), (  #338 (line in Coconut source)
            WINDOWS,  #340 (line in Coconut source)
            "c:\\Users\\myself\\example.hs",  #341 (line in Coconut source)
            "file:///c:/Users/myself/example.hs")])  #342 (line in Coconut source)
@_coconut_lazy_annotated  #346 (line in Coconut source)
def test_paths_and_uris(system: str, path: str, uri: str):  #346 (line in Coconut source)
    assert platformAwareFilePathToUri(system, path) == Uri(uri)  #347 (line in Coconut source)
    assert platformAwareUriToFilePath(system, Uri(uri)) == Just(path)  #348 (line in Coconut source)



def test_windows_paths_with_slashes():  #351 (line in Coconut source)
    assert platformAwareFilePathToUri(WINDOWS, "./Functional.hs") == Uri(  #352 (line in Coconut source)
        "file:///./Functional.hs")  #353 (line in Coconut source)
    assert platformAwareFilePathToUri(WINDOWS, "c:/Functional.hs") == Uri(  #355 (line in Coconut source)
        "file:///c:/Functional.hs")  #356 (line in Coconut source)



def test_relative_path_as_uri():  #360 (line in Coconut source)
    assert parseURI("file://./Functional.hs") == Just(  #361 (line in Coconut source)
        URI("file:", Just(URIAuth("", ".", "")), "/Functional.hs", "", ""))  #362 (line in Coconut source)



@_coconut_tco  #366 (line in Coconut source)
def _segment(without: str) -> Gen[str]:  #366 (line in Coconut source)
    return _coconut_tail_call_of(listOf1(  #367 (line in Coconut source)
        (suchThat)(arbitraryUnicodeChar, (lambda c: c not in without and c not in "\ufffe\uffff"))  #369 (line in Coconut source)
        ).__fmap__)("".join)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_segment)  #366 (line in Coconut source)


POSIX_PATHS = listOf1(_segment("/")).__fmap__(lambda parts: "/" + "/".join(parts))  #373 (line in Coconut source)
WINDOWS_PATHS = listOf1(_segment("/\\:.")).__bind__(  #374 (line in Coconut source)
    lambda parts: elements(["/", "\\"]).__fmap__(lambda sep: sep.join(["C:", *parts])))  #375 (line in Coconut source)
SOME = stdArgs._replace(chatty=False)  #377 (line in Coconut source)


def test_any_posix_path():  #380 (line in Coconut source)
    assertProperty(  #381 (line in Coconut source)
        forAll(  #382 (line in Coconut source)
            POSIX_PATHS,  #383 (line in Coconut source)
            lambda path: platformAwareUriToFilePath(  #384 (line in Coconut source)
                "posix", platformAwareFilePathToUri("posix", path))  #385 (line in Coconut source)
            == Just(path)),  #387 (line in Coconut source)
        args=SOME)  #389 (line in Coconut source)



def test_any_windows_path():  #393 (line in Coconut source)
    assertProperty(  #394 (line in Coconut source)
        forAll(  #395 (line in Coconut source)
            WINDOWS_PATHS,  #396 (line in Coconut source)
            lambda path: platformAwareUriToFilePath(  #397 (line in Coconut source)
                WINDOWS, platformAwareFilePathToUri(WINDOWS, path))  #398 (line in Coconut source)
            == Just(path.replace("/", "\\"))),  #400 (line in Coconut source)
        args=SOME)  #402 (line in Coconut source)



def test_normalized_uris():  #406 (line in Coconut source)
    assert toNormalizedUri(  #407 (line in Coconut source)
        Uri("http://server/path%C3%B1?param=%C3%B1")  #408 (line in Coconut source)
        ) == toNormalizedUri(Uri("http://server/path%c3%b1?param=%c3%b1"))  #409 (line in Coconut source)
    assert toNormalizedUri(Uri("file:///path%2A")) == toNormalizedUri(  #410 (line in Coconut source)
        Uri("file:///path%2a"))  #411 (line in Coconut source)



@pytest.mark.parametrize("name", ["path;part#fragmen?param=val", "ca%C3%B1a"])  #415 (line in Coconut source)
@_coconut_lazy_annotated  #416 (line in Coconut source)
def test_normalized_paths(name: str):  #416 (line in Coconut source)
    path = native("/" + name)  #417 (line in Coconut source)
    uri = toNormalizedUri(filePathToUri(path))  #418 (line in Coconut source)
    assert uriToFilePath(fromNormalizedUri(uri)) == Just(path)  #419 (line in Coconut source)
    normalized = toNormalizedFilePath(path)  #420 (line in Coconut source)
    assert normalizedFilePathToUri(normalized) == uri  #421 (line in Coconut source)
    assert uriToNormalizedFilePath(uri).__fmap__(fromNormalizedFilePath) == Just(path)  #422 (line in Coconut source)


# Virtual files



@_coconut_tco  #428 (line in Coconut source)
def _change(where_: Range, new: str) -> TextDocumentContentChangePartial:  #428 (line in Coconut source)
    return _coconut_tail_call_of(TextDocumentContentChangePartial)(where_, new)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change)  #428 (line in Coconut source)


def test_changes_go_in_order():  #432 (line in Coconut source)
    _, undone = applyChanges(  #433 (line in Coconut source)
        "abc", [_change(mkRange(0, i, 0, i + 1), "") for i in (2, 1, 0)])  #434 (line in Coconut source)
    assert undone == "", TYPE_CHECKING or _coconut_assert_msg('undone == ""', 'undone', undone)  #436 (line in Coconut source)
    _, redone = applyChanges(  #437 (line in Coconut source)
        "", [_change(mkRange(0, i, 0, i), c) for i, c in zip((1, 2, 3), "abc")])  #438 (line in Coconut source)
    assert redone == "abc", TYPE_CHECKING or _coconut_assert_msg('redone == "abc"', 'redone', redone)  #440 (line in Coconut source)



SOURCE = "abcdg\nmodule Foo where\n-- fooo\nfoo :: Int\n"  #443 (line in Coconut source)


@pytest.mark.parametrize(  #446 (line in Coconut source)
    "text, where_, new, lines", [(  #447 (line in Coconut source)
            SOURCE,  #450 (line in Coconut source)
            mkRange(2, 1, 2, 5),  #451 (line in Coconut source)
            "",  #452 (line in Coconut source)
            ["abcdg", "module Foo where", "-oo", "foo :: Int"]),  #453 (line in Coconut source)
        (SOURCE, mkRange(2, 0, 3, 0), "", ["abcdg", "module Foo where", "foo :: Int"]),  #455 (line in Coconut source)
        (SOURCE, mkRange(1, 0, 3, 0), "", ["abcdg", "foo :: Int"]), (  #456 (line in Coconut source)
            SOURCE,  #458 (line in Coconut source)
            mkRange(1, 16, 1, 16),  #459 (line in Coconut source)
            "\n-- new",  #460 (line in Coconut source)
            ["abcdg", "module Foo where", "-- new", "-- fooo", "foo :: Int"]), (  #461 (line in Coconut source)
            # past the end of its line
            "module Foo where\nfoo = bb\n",  #465 (line in Coconut source)
            mkRange(1, 8, 1, 8),  #466 (line in Coconut source)
            "\n-- fooo\nfoo :: Int",  #467 (line in Coconut source)
            ["module Foo where", "foo = bb", "-- fooo", "foo :: Int"]),  #468 (line in Coconut source)
        # in UTF-16's units
        ("a𐐀b\na𐐀b\n", mkRange(1, 0, 1, 3), "𐐀𐐀", ["a𐐀b", "𐐀𐐀b"])])  #471 (line in Coconut source)
@_coconut_lazy_annotated  #474 (line in Coconut source)
def test_changes(text: str, where_: Range, new: str, lines: _coconut.typing.Sequence[str]):  #474 (line in Coconut source)
    _, changed = applyChange(text, _change(where_, new))  #475 (line in Coconut source)
    assert changed.splitlines() == lines  #476 (line in Coconut source)



CODE_POINTS = [(0, 0), (1, 1), (2, None), (3, 2), (4, 3), (5, 4), (6, None)]  #479 (line in Coconut source)


@pytest.mark.parametrize("units, points", CODE_POINTS)  #482 (line in Coconut source)
@_coconut_lazy_annotated  #483 (line in Coconut source)
def test_code_points(units: int, points: _coconut.typing.Optional[int]):  #483 (line in Coconut source)
    file = VirtualFile(0, 0, "a𐐀b\na𐐀b\n", Just(LanguageKind.Haskell))  #484 (line in Coconut source)
    found = positionToCodePointPosition(file, Position(1, units))  #485 (line in Coconut source)
    if points is None:  #486 (line in Coconut source)
        assert found == nothing, TYPE_CHECKING or _coconut_assert_msg('found == nothing', 'found', found, 'nothing', nothing)  #487 (line in Coconut source)
    else:  #488 (line in Coconut source)
        assert found == Just(CodePointPosition(1, points))  #489 (line in Coconut source)
        assert codePointPositionToPosition(  #490 (line in Coconut source)
            file, CodePointPosition(1, points)  #491 (line in Coconut source)
            ) == Just(Position(1, units))  #492 (line in Coconut source)



def test_code_points_outside():  #495 (line in Coconut source)
    file = VirtualFile(0, 0, "a𐐀b\na𐐀b\n", Just(LanguageKind.Haskell))  #496 (line in Coconut source)
    assert [  #497 (line in Coconut source)
        positionToCodePointPosition(file, Position(*p)) for p in [(2, 1), (3, 0)]  #498 (line in Coconut source)
        ] == [nothing, nothing]  #499 (line in Coconut source)
    assert [  #500 (line in Coconut source)
        codePointPositionToPosition(file, CodePointPosition(*p))  #501 (line in Coconut source)
        for p in [(1, 5), (2, 1), (3, 0)]  #502 (line in Coconut source)
        ] == [nothing, nothing, nothing]  #503 (line in Coconut source)


# Diagnostics


URI_ = toNormalizedUri(Uri("uri"))  #508 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def _diagnostic(  #511 (line in Coconut source)
    source: str,  #512 (line in Coconut source)
    text: str,  #513 (line in Coconut source)
    within: Range=mkRange(0, 1, 3, 0)  #514 (line in Coconut source)
    ) -> Diagnostic:  #515 (line in Coconut source)
    return _coconut_tail_call_of(Diagnostic)(  #516 (line in Coconut source)
        within,  #517 (line in Coconut source)
        text,  #518 (line in Coconut source)
        source=Just(source),  #519 (line in Coconut source)
        relatedInformation=Just(  #520 (line in Coconut source)
            [DiagnosticRelatedInformation(Location(Uri("file"), within), text),]))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diagnostic)  #511 (line in Coconut source)


def _stored(version: _coconut.typing.Optional[int], *diagnostics: Diagnostic) -> T.Any:  #526 (line in Coconut source)
    return {  #527 (line in Coconut source)
        URI_: StoreItem(  #528 (line in Coconut source)
            nothing if version is None else Just(version),  #529 (line in Coconut source)
            partitionBySource(diagnostics))}  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stored)  #526 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def _updated(store: T.Any, version: _coconut.typing.Optional[int], *diagnostics: Diagnostic) -> T.Any:  #535 (line in Coconut source)
    return _coconut_tail_call_of(updateDiagnostics)(  #536 (line in Coconut source)
        store,  #537 (line in Coconut source)
        URI_,  #538 (line in Coconut source)
        nothing if version is None else Just(version),  #539 (line in Coconut source)
        partitionBySource(diagnostics))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #535 (line in Coconut source)


A1, B1, A2 = (  #544 (line in Coconut source)
    _diagnostic("hlint", "a1"),  #545 (line in Coconut source)
    _diagnostic("ghcmod", "b1"),  #546 (line in Coconut source)
    _diagnostic("hlint", "a2"))  #547 (line in Coconut source)


def test_updating_diagnostics():  #551 (line in Coconut source)
    before = _updated(_coconut_frozendict(), None, A1, B1)  #552 (line in Coconut source)
    assert before == _stored(None, A1, B1)  #553 (line in Coconut source)
    # the same version: the other source's stay
    assert _updated(before, None, A2) == _stored(None, A2, B1)  #555 (line in Coconut source)
    # a new one: they don't
    assert _updated(_updated(_coconut_frozendict(), 1, A1, B1), 2, A2) == _stored(2, A2)  #557 (line in Coconut source)



def test_a_source_without_diagnostics():  #560 (line in Coconut source)
    after = updateDiagnostics(  #561 (line in Coconut source)
        _stored(None, A1, B1), URI_, nothing, _coconut_frozendict({Just("ghcmod"): ()}))  #562 (line in Coconut source)
    assert after[URI_].diagnostics == {Just("hlint"): (A1,), Just("ghcmod"): ()}  #564 (line in Coconut source)



def test_getting_diagnostics():  #567 (line in Coconut source)
    later = mkRange(4, 1, 5, 0)  #568 (line in Coconut source)
    a, b, c, d = (  #569 (line in Coconut source)
        _diagnostic("hlint", "a", later),  #570 (line in Coconut source)
        _diagnostic("ghcmod", "b", later),  #571 (line in Coconut source)
        _diagnostic("hlint", "c"),  #572 (line in Coconut source)
        _diagnostic("ghcmod", "d"))  #573 (line in Coconut source)
    store = _stored(1, a, b, c, d)  #575 (line in Coconut source)

    @_coconut_tco  #577 (line in Coconut source)
    def found(most: int, among: T.Any) -> T.Any:  #577 (line in Coconut source)
        return _coconut_tail_call_of(getDiagnosticParamsFor(most, among, URI_).__fmap__)(lambda p: list(p.diagnostics))  #578 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"int": lambda: int, "T": lambda: T})  #577 (line in Coconut source)


    assert found(100, store) == Just([d, c, b, a])  #580 (line in Coconut source)
    assert found(2, store) == Just([d, c])  #581 (line in Coconut source)
    assert found(1, store) == Just([d,])  #582 (line in Coconut source)
    assert found(100, flushBySource(store, Just("hlint"))) == Just([d, b])  #583 (line in Coconut source)
    assert fromJust(getDiagnosticParamsFor(1, store, URI_)).version == Just(1)  #584 (line in Coconut source)


# Capabilities



def test_capabilities_by_version():  #590 (line in Coconut source)
    old = fullClientCapsForVersion(LSPVersion(3, 9))  #591 (line in Coconut source)
    assert fromJust(old.textDocument).foldingRange == nothing  #592 (line in Coconut source)
    assert fromJust(fullLatestClientCaps.textDocument).foldingRange != nothing  #593 (line in Coconut source)
    assert dynamicRegistrationSupported(SMethod_TextDocumentHover, old)  #594 (line in Coconut source)
    assert not dynamicRegistrationSupported(SMethod_TextDocumentFoldingRange, old)  #595 (line in Coconut source)
    assert dynamicRegistrationSupported(  #596 (line in Coconut source)
        SMethod_TextDocumentFoldingRange, fullLatestClientCaps)  #597 (line in Coconut source)



def test_watch_kinds():  #601 (line in Coconut source)
    both = combineWatchKinds([WatchKind.Create, WatchKind.Delete])  #602 (line in Coconut source)
    assert int(both) == 5  #603 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Union[WatchKind, int]  #604 (line in Coconut source)
    assert parsed(_coconut.Annotated['_coconut.typing.Union[WatchKind, int]', _coconut_type_expr_0], toJSON(both)) == Right(both)  #604 (line in Coconut source)
