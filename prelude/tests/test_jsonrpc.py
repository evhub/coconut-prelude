#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x285cf34c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_jsonrpc.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Network.JSONRPC, which are mostly Haskell's."""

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



import socket  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import IO  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Nothing  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import mapM_  #8 (line in Coconut source)
from prelude import mappend  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import pure  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #11 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBMChan import closeTBMChan  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBMChan import readTBMChan  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBMChan import writeTBMChan  #14 (line in Coconut source)
from prelude.Control.Exception import Handler  #17 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #18 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #20 (line in Coconut source)
from prelude.Control.Retry import constantDelay  #21 (line in Coconut source)
from prelude.Control.Retry import limitRetries  #21 (line in Coconut source)
from prelude.Control.Retry import recovering  #21 (line in Coconut source)
from prelude.Data.Aeson import Null  #22 (line in Coconut source)
from prelude.Data.Aeson import Number  #22 (line in Coconut source)
from prelude.Data.Aeson import String  #22 (line in Coconut source)
from prelude.Data.Aeson import Value  #22 (line in Coconut source)
from prelude.Data.Aeson import decode  #22 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #22 (line in Coconut source)
from prelude.Data.Aeson import encode  #22 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #22 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #22 (line in Coconut source)
from prelude.Data.Conduit import fuse  #25 (line in Coconut source)
from prelude.Data.Conduit import sourceToList  #25 (line in Coconut source)
import prelude.Data.Conduit.Combinators as C  #26 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkNull  #27 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #27 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #28 (line in Coconut source)
from prelude.Data.IORef import newIORef  #28 (line in Coconut source)
from prelude.Data.IORef import readIORef  #28 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #29 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Network.JSONRPC")  # NOQA (all of it is tested)  #30 (line in Coconut source)
from prelude.Network.JSONRPC import *  # NOQA (all of it is tested)  #30 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #30 (line in Coconut source)
from prelude.System.Timeout import timeout  #31 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #32 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #32 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #32 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #32 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #32 (line in Coconut source)
from prelude.Test.QuickCheck import listOf  #32 (line in Coconut source)
from prelude.Test.QuickCheck import oneof  #32 (line in Coconut source)
from prelude.Test.QuickCheck import resize  #32 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #32 (line in Coconut source)


SOME = stdArgs._replace(maxSuccess=60, chatty=False)  #37 (line in Coconut source)


# Random messages:


_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #43 (line in Coconut source)
_coconut_type_expr_1 = lambda: not TYPE_CHECKING and T.Dict[str, int]  #43 (line in Coconut source)
values: Gen[Value] = oneof([  #43 (line in Coconut source)
    arbitrary(str).__fmap__(String),  #44 (line in Coconut source)
    arbitrary(int).__fmap__(Number),  #45 (line in Coconut source)
    arbitrary(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0]).__fmap__(toJSON),  #46 (line in Coconut source)
    arbitrary(_coconut.Annotated['T.Dict[str, int]', _coconut_type_expr_1]).__fmap__(toJSON)])  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
maybe_values: Gen[Value] = oneof([pure(Null()), values])  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
ids: Gen[Id] = oneof([arbitrary(int).__fmap__(IdInt), arbitrary(str).__fmap__(IdTxt)])  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
vers: Gen[Ver] = elements([V1(), V2()])  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


@do  #54 (line in Coconut source)
@_coconut_lazy_annotated  #55 (line in Coconut source)
async def an_error() -> Gen[AnyErrorObj]:  #55 (line in Coconut source)
    return pure(ErrorObj(  #56 (line in Coconut source)
        await arbitrary(str), await arbitrary(int), await maybe_values))  #57 (line in Coconut source)



errors: Gen[AnyErrorObj] = oneof([  #61 (line in Coconut source)
    an_error(), arbitrary(str).__fmap__(_coconut_base_compose(String, (ErrorVal, 0, False)))])  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


@do  #66 (line in Coconut source)
@_coconut_lazy_annotated  #67 (line in Coconut source)
async def a_request() -> Gen[AnyRequest]:  #67 (line in Coconut source)
    ver = await vers  #68 (line in Coconut source)
    name = await arbitrary(str)  #69 (line in Coconut source)
    params = await maybe_values  #70 (line in Coconut source)
    id_ = await ids  #71 (line in Coconut source)
    return pure(  #72 (line in Coconut source)
        Notif(ver, name, params) if await arbitrary(bool)  #73 (line in Coconut source)
        else Request(ver, name, params, id_))  #74 (line in Coconut source)



@do  #78 (line in Coconut source)
@_coconut_lazy_annotated  #79 (line in Coconut source)
async def a_response() -> Gen[AnyResponse]:  #79 (line in Coconut source)
    ver = await vers  #80 (line in Coconut source)
    id_ = await ids  #81 (line in Coconut source)
    err = await errors  #82 (line in Coconut source)
    result = await values  #83 (line in Coconut source)
    return elements([  #84 (line in Coconut source)
        Response(ver, result, id_), ResponseError(ver, err, id_), OrphanError(ver, err)])  #85 (line in Coconut source)



single_messages: Gen[Message] = oneof([  #89 (line in Coconut source)
    a_request().__fmap__(MsgRequest), a_response().__fmap__(MsgResponse)])  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
messages: Gen[Message] = oneof([  #92 (line in Coconut source)
    single_messages, resize(4, listOf(single_messages)).__fmap__(MsgBatch)])  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)


def test_round_trips() -> None:  #97 (line in Coconut source)
    def same(tp: T.Any) -> (_coconut.typing.Callable[[T.Any], bool]):  #98 (line in Coconut source)
        return lambda x: parseJSON(tp, toJSON(x)) == Right(x)  #98 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "bool": lambda: bool})  #98 (line in Coconut source)


    assertProperty(forAll(a_request(), same(AnyRequest)), SOME)  #100 (line in Coconut source)
    assertProperty(forAll(a_response(), same(AnyResponse)), SOME)  #101 (line in Coconut source)
    assertProperty(forAll(messages, same(Message)), SOME)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_round_trips)  #97 (line in Coconut source)


@pytest.mark.parametrize("message,written", [(  #105 (line in Coconut source)
        Request(V2(), "subtract", toJSON([42, 23]), IdInt(1)),  #107 (line in Coconut source)
        '{"jsonrpc":"2.0","method":"subtract","id":1,"params":[42,23]}'),  #108 (line in Coconut source)
    (Notif(V2(), "foobar", Null()), '{"jsonrpc":"2.0","method":"foobar"}'),  #110 (line in Coconut source)
    (Notif(V1(), "foobar", Null()), '{"method":"foobar","id":null,"params":null}'),  #111 (line in Coconut source)
    (Response(V2(), Number(19), IdInt(1)), '{"jsonrpc":"2.0","id":1,"result":19}'),  #112 (line in Coconut source)
    (Response(V1(), Number(1), IdTxt("a")), '{"id":"a","result":1,"error":null}'), (  #113 (line in Coconut source)
        ResponseError(V2(), errorMethod("foobar"), IdTxt("1")),  #115 (line in Coconut source)
        '{"jsonrpc":"2.0","id":"1","error":'  #116 (line in Coconut source)
        + '{"message":"Method not found","code":-32601,"data":"foobar"}}'), (  #117 (line in Coconut source)
        OrphanError(V1(), ErrorVal(String("oh"))),  #120 (line in Coconut source)
        '{"id":null,"error":"oh","result":null}')])  #121 (line in Coconut source)
@_coconut_lazy_annotated  #124 (line in Coconut source)
def test_written(message, written) -> None:  #124 (line in Coconut source)
    assert parseJSON(Value, toJSON(message)) == eitherDecode(Value, written)  #125 (line in Coconut source)


# Bytes:



@_coconut_tco  #131 (line in Coconut source)
def _decoded(pieces: _coconut.typing.Sequence[bytes], ver: Ver=V2()) -> T.List[T.Any]:  #131 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(sourceToList(fuse(yieldMany(pieces), decodeConduit(ver))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #131 (line in Coconut source)


def _cut(s: bytes, n: int) -> _coconut.typing.Sequence[bytes]:  #135 (line in Coconut source)
    return [s[i:i + n] for i in range(0, len(s), n)]  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #135 (line in Coconut source)


def test_conduits() -> None:  #138 (line in Coconut source)
    def prop(sent: _coconut.typing.Sequence[Message], n: int) -> bool:  #139 (line in Coconut source)
        written = unIO(sourceToList(fuse(yieldMany(sent), encodeConduit())))  #140 (line in Coconut source)
        return _decoded(_cut(b"".join(written), n)) == [Right(toJSON(x)) for x in sent]  #141 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"_coconut": lambda: _coconut, "Message": lambda: Message, "int": lambda: int, "bool": lambda: bool})  #139 (line in Coconut source)


    assertProperty(forAll(resize(6, listOf(messages)), lambda sent: (  #143 (line in Coconut source)
        forAll(elements([1, 2, 7, 16, 1000]), lambda n: prop(sent, n))))  #144 (line in Coconut source)
        , SOME)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conduits)  #138 (line in Coconut source)


def test_garbage() -> None:  #148 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def prop(pieces: _coconut.typing.Sequence[_coconut.typing.Sequence[int]]) -> bool:  #149 (line in Coconut source)
        found = _decoded([bytes((n % 256 for n in piece)) for piece in pieces])  #150 (line in Coconut source)
        return _coconut_tail_call_of(all)([(isinstance)(x, (Left, Right)) for x in found])  #151 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "bool": lambda: bool})  #149 (line in Coconut source)


    assertProperty(prop, SOME)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_garbage)  #148 (line in Coconut source)


@pytest.mark.parametrize("pieces,found", [  #156 (line in Coconut source)
    ([b"1 2", b"3"], [1, 23]),  #157 (line in Coconut source)
    ([b"[1.", b"5,", b"-", b"2e", b"1, tr", b"ue]"], [[1.5, -20, True],]),  #158 (line in Coconut source)
    ([b'"a\\', b'"b\\u00', b'e9"'], ['a"b\u00e9',]),  #159 (line in Coconut source)
    ([b'"\xc3', b'\xa9"'], ["\u00e9",]),  #160 (line in Coconut source)
    ([b'{"a": "}', b'"}[]{', b"}"], [{"a": "}"}, [], {}]),  #161 (line in Coconut source)
    ([b"  ", b"\n"], []),  #162 (line in Coconut source)
    ([b"null", b"{}\n{}"], [None, {}, {}])])  #163 (line in Coconut source)
@_coconut_lazy_annotated  #165 (line in Coconut source)
def test_pieces(pieces, found) -> None:  #165 (line in Coconut source)
    assert _decoded(pieces) == [Right(toJSON(x)) for x in found]  #166 (line in Coconut source)



@pytest.mark.parametrize("pieces,text", [  #169 (line in Coconut source)
    ([b'{"method": "foobar, "params": "bar", "baz]',], None),  #170 (line in Coconut source)
    ([b"[1,", b"2"], "[1,2"),  #171 (line in Coconut source)
    ([b"[1 2]", b""], "[1 2]"),  #172 (line in Coconut source)
    ([b'"\xff"',], '"\ufffd"')])  #173 (line in Coconut source)
@_coconut_lazy_annotated  #175 (line in Coconut source)
def test_bad_json(pieces, text) -> None:  #175 (line in Coconut source)
    [found] = _decoded(pieces)  #176 (line in Coconut source)
    assert found.x.getError.getErrCode == -32700, TYPE_CHECKING or _coconut_assert_msg('found.x.getError.getErrCode == -32700', 'found.x.getError.getErrCode', found.x.getError.getErrCode)  #177 (line in Coconut source)
    assert text is None or found.x.getError.getErrData == String(text)  #178 (line in Coconut source)



def test_long_values() -> None:  #181 (line in Coconut source)
    one = toJSON([{"key": "[" * 50, "n": n} for n in range(20000)])  #182 (line in Coconut source)
    written = encode(one) + b"[3"  #183 (line in Coconut source)
    assert _decoded([*_cut(written, 4096), b"]"]) == [Right(one), Right(toJSON([3,]))]  #184 (line in Coconut source)


# What a session does:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_values)  #181 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _process(ignore: bool, *incoming: T.Any) -> (_coconut.typing.Tuple[T.List[T.Any], T.List[T.Any]]):  #190 (line in Coconut source)
    """What's sent, and what there is to answer, after something has come in."""  #191 (line in Coconut source)

    @do  #193 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #194 (line in Coconut source)
    async def run() -> IO[T.Any]:  #194 (line in Coconut source)
        qs = await atomically(initSession(V2(), ignore))  #195 (line in Coconut source)
        await atomically(mapM_(  #196 (line in Coconut source)
            lambda x: writeTBMChan(  #197 (line in Coconut source)
                qs.inCh, x if (isinstance)(x, Left) else Right(toJSON(x)))  #198 (line in Coconut source)
            , incoming))  #199 (line in Coconut source)
        await atomically(closeTBMChan(qs.inCh))  #201 (line in Coconut source)
        await runReaderT(processIncoming(), qs)  #202 (line in Coconut source)
        await atomically(closeTBMChan(qs.outCh))  #203 (line in Coconut source)
        sent = await _all_of(qs.outCh)  #204 (line in Coconut source)
        return pure((sent, [] if ignore else await _all_of(fromJust(qs.reqCh))))  #205 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(run())  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_process)  #190 (line in Coconut source)


@do  #210 (line in Coconut source)
@_coconut_lazy_annotated  #211 (line in Coconut source)
async def _all_of(chan: T.Any) -> IO[T.List[T.Any]]:  #211 (line in Coconut source)
    _coconut_case_match_to_0 = await atomically(readTBMChan(chan))  #212 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #213 (line in Coconut source)
    if TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #213 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #213 (line in Coconut source)
        x = _coconut.unmatched  #213 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #213 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #213 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #213 (line in Coconut source)
            _coconut_case_match_check_0 = True  #213 (line in Coconut source)
    if _coconut_case_match_check_0:  #213 (line in Coconut source)
        x = _coconut_match_set_name_x  #213 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #213 (line in Coconut source)
        return pure([x, *await _all_of(chan)])  #214 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #215 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #215 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #215 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #215 (line in Coconut source)
                _coconut_case_match_check_0 = True  #215 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #215 (line in Coconut source)
            return pure([])  #216 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #212 (line in Coconut source)
        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #212 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #212 (line in Coconut source)
                _coconut.match_already_handled()  #212 (line in Coconut source)
            else:  #212 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #212 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #212 (line in Coconut source)


_REQ = Request(V2(), "a", Null(), IdInt(1))  #219 (line in Coconut source)
_NOTIF = Notif(V2(), "b", toJSON([1,]))  #220 (line in Coconut source)
_NO_METHOD = MsgResponse(ResponseError(V2(), errorMethod("a"), IdInt(1)))  #221 (line in Coconut source)


def test_incoming() -> None:  #224 (line in Coconut source)
    assert _process(False, _REQ, _NOTIF) == (  #225 (line in Coconut source)
        [], [SingleRequest(_REQ), SingleRequest(_NOTIF)])  #226 (line in Coconut source)
    assert _process(True, _REQ, _NOTIF) == ([_NO_METHOD,], [])  #228 (line in Coconut source)
    assert _process(False, [_REQ, _NOTIF]) == ([], [BatchRequest([_REQ, _NOTIF]),])  #229 (line in Coconut source)
    assert _process(True, [_REQ, _NOTIF]) == ([MsgBatch([_NO_METHOD,]),], [])  #230 (line in Coconut source)
    wrong = OrphanError(V2(), errorParse(b"?"))  #231 (line in Coconut source)
    assert _process(False, Left(wrong)) == ([MsgResponse(wrong),], [])  #232 (line in Coconut source)

    invalid = lambda x: MsgResponse(OrphanError(V2(), errorInvalid(toJSON(x))))  #234 (line in Coconut source)
    assert _process(False, [], 3, {"a": 1}) == (  #235 (line in Coconut source)
        [invalid([]), invalid(3), invalid({"a": 1})], [])  #236 (line in Coconut source)
    assert _process(False, [1, 2]) == ([MsgBatch([invalid(1), invalid(2)]),], [])  #239 (line in Coconut source)
    # (Haskell leaves out what's wrong here, which the specification doesn't)
    assert _process(False, [1, _REQ]) == (  #241 (line in Coconut source)
        [MsgBatch([invalid(1),]),],  #242 (line in Coconut source)
        [BatchRequest([_REQ,]),])  #243 (line in Coconut source)
    # (nobody is waiting for these)
    assert _process(False, Response(V2(), Number(1), IdInt(5)), wrong) == ([], [])  #246 (line in Coconut source)


# Types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_incoming)  #224 (line in Coconut source)


class _coconut_union_Req(_coconut.union_base):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    if TYPE_CHECKING:  #252 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Now], _coconut.typing.Type[Add], _coconut.typing.Type[Divide], _coconut.typing.Type[Said], _coconut.typing.Type[Own]], ...]]'  #252 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Req]]'  #252 (line in Coconut source)
    else:  #252 (line in Coconut source)
        _coconut_union_variants = ('Now', 'Add', 'Divide', 'Said', 'Own')  #252 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Req = _coconut.class_named(_coconut_py_str('Req'))(_coconut_union_Req)  #252 (line in Coconut source)
class Now(_coconut_union_Req, _coconut.collections.namedtuple("Now", ()), _coconut.union_variant):  #253 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ()  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)

class Add(_coconut_union_Req, _coconut.NamedTuple("Add", [("x", 'int'), ("y", 'int')]), _coconut.union_variant):  #254 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ('x', 'y')  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        x: int  #254 (line in Coconut source)
        y: int  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #254 (line in Coconut source)
class Divide(_coconut_union_Req, _coconut.NamedTuple("Divide", [("x", 'int'), ("y", 'int')]), _coconut.union_variant):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('x', 'y')  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        x: int  #255 (line in Coconut source)
        y: int  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #255 (line in Coconut source)

class Said(_coconut_union_Req, _coconut.NamedTuple("Said", [("text", 'str')]), _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('text',)  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        text: str  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)
    __isNotif__ = True  #258 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #258 (line in Coconut source)

class Own(_coconut_union_Req, _coconut.NamedTuple("Own", [("x", 'int')]), _coconut.union_variant):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('x',)  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        x: int  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    __rpcMethod__ = "math/own"  #261 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #261 (line in Coconut source)

if TYPE_CHECKING:  #252 (line in Coconut source)
    Req: _coconut.typing.TypeAlias = Now | Add | Divide | Said | Own  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    _coconut_union_Req.__union_variants__ = (Now, Add, Divide, Said, Own)  #252 (line in Coconut source)
    _coconut_union_Req.__union__ = _coconut_union_Req  #252 (line in Coconut source)
    Req = _coconut_union_Req  #252 (line in Coconut source)

def test_types() -> None:  #264 (line in Coconut source)
    assert buildRequest(V2(), Add(1, 2), IdInt(3)) == Request(  #265 (line in Coconut source)
        V2(), "add", toJSON({"x": 1, "y": 2}), IdInt(3))  #266 (line in Coconut source)
    assert buildRequest(V2(), Now(), IdInt(3)) == Request(V2(), "now", Null(), IdInt(3))  #268 (line in Coconut source)
    assert (isinstance)(buildRequest(V2(), Said("a"), IdInt(3)), Notif)  #269 (line in Coconut source)
    assert requestMethod(Own(1)) == "math/own" and requestMethod(toJSON(1)) == "json"  #270 (line in Coconut source)

    ask: T.Any = lambda name, params: fromRequest(  #272 (line in Coconut source)
        Req, Request(V2(), name, toJSON(params), IdInt(1)))  #273 (line in Coconut source)
    assert ask("add", {"x": 1, "y": 2}) == Right(Add(1, 2)) == ask("add", [1, 2])  #275 (line in Coconut source)
    assert ask("now", None) == Right(Now()) == ask("now", []) == ask("now", {})  #276 (line in Coconut source)
    assert ask("math/own", [1,]) == Right(Own(1))  #277 (line in Coconut source)
    assert ask("nope", []) == Left(errorMethod("nope"))  #278 (line in Coconut source)
    assert ask("add", [1,]).x.getErrCode == -32602  #279 (line in Coconut source)
    assert fromError(ErrorObj("Oh", 3, Number(1))) == "3: Oh: 1"  #280 (line in Coconut source)
    assert fromError(ErrorVal(String("no"))) == "no"  #281 (line in Coconut source)
    assert (  #282 (line in Coconut source)
        errorId(IdTxt("x")) == ErrorObj("Id not recognized", -32000, String("x"))  #283 (line in Coconut source)
        and fromId(IdInt(3)) == "3")  #284 (line in Coconut source)


# Both ends:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #264 (line in Coconut source)


def _respond(said: T.Any) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #291 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        @_coconut_tco  #292 (line in Coconut source)
        def respond(req: Req) -> T.Any:  #292 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #292 (line in Coconut source)
                if _coconut.isinstance(req, Now) or _coconut.isinstance(req, Add) or _coconut.isinstance(req, Divide) or _coconut.isinstance(req, Said) or _coconut.isinstance(req, Own):  #292 (line in Coconut source)
                    pass  #292 (line in Coconut source)
                else:  #292 (line in Coconut source)
                    _coconut.match_must_be_total(req)  #292 (line in Coconut source)
            if _coconut.isinstance(req, Now):  #294 (line in Coconut source)
                return pure(Right("now"))  #294 (line in Coconut source)
            if _coconut.isinstance(req, Add):  #295 (line in Coconut source)
                _coconut_case_x_0 = req.x  #295 (line in Coconut source)
                _coconut_case_y_0 = req.y  #295 (line in Coconut source)
                return pure(Right(_coconut_case_x_0 + _coconut_case_y_0))  #295 (line in Coconut source)
            if _coconut.isinstance(req, Divide) and req.y == 0:  #296 (line in Coconut source)
                return pure(Left(ErrorObj("Division by zero", 1)))  #296 (line in Coconut source)
            if _coconut.isinstance(req, Divide):  #297 (line in Coconut source)
                _coconut_case_x_1 = req.x  #297 (line in Coconut source)
                _coconut_case_y_1 = req.y  #297 (line in Coconut source)
                return pure(Right(_coconut_case_x_1 // _coconut_case_y_1))  #297 (line in Coconut source)
            if _coconut.isinstance(req, Said):  #298 (line in Coconut source)
                text = req.text  #298 (line in Coconut source)
                return liftIO(putMVar(said, text)).__fmap__(const(Right(())))  #298 (line in Coconut source)
            if _coconut.isinstance(req, Own):  #299 (line in Coconut source)
                _coconut_case_x_2 = req.x  #299 (line in Coconut source)
                return sendRequest(Own(_coconut_case_x_2 + 1), int).__fmap__(  #299 (line in Coconut source)
                    lambda answer: Right(f"the client says {T.cast(T.Any, answer).x.x}"))  #300 (line in Coconut source)

            raise _coconut.NotImplementedError  #292 (line in Coconut source)
    else:  #292 (line in Coconut source)
        @_coconut_tco  #292 (line in Coconut source)
        @_coconut_match_params('1 req', {"req": 'Req', "return": 'T.Any'}, closure={"Req": lambda: Req, "T": lambda: T})  #292 (line in Coconut source)
        def respond(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #292 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
            if not _coconut_match_check_0:  #294 (line in Coconut source)
                if _coconut_match_args_len == 1:  #294 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #294 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Now if TYPE_CHECKING or _coconut_type(Now) is _coconut_type else _coconut_checkable(Now)):  #294 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Now and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Now, 'Now', 0)  #294 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #294 (line in Coconut source)
                            if not _coconut_match_kwargs:  #294 (line in Coconut source)
                                _coconut_match_check_0 = True  #294 (line in Coconut source)
                if _coconut_match_check_0:  #294 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(Right("now"))  #294 (line in Coconut source)

            if not _coconut_match_check_0:  #295 (line in Coconut source)
                if _coconut_match_args_len == 1:  #295 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #295 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Add if TYPE_CHECKING or _coconut_type(Add) is _coconut_type else _coconut_checkable(Add)):  #295 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Add and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Add, 'Add', 2)  #295 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #295 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #295 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_5[1]  #295 (line in Coconut source)
                            if not _coconut_match_kwargs:  #295 (line in Coconut source)
                                _coconut_match_check_0 = True  #295 (line in Coconut source)
                if _coconut_match_check_0:  #295 (line in Coconut source)
                    x = _coconut_match_set_name_x  #295 (line in Coconut source)
                    y = _coconut_match_set_name_y  #295 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(Right(x + y))  #295 (line in Coconut source)

            if not _coconut_match_check_0:  #296 (line in Coconut source)
                if not TYPE_CHECKING:  #296 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Divide if TYPE_CHECKING or _coconut_type(Divide) is _coconut_type else _coconut_checkable(Divide))) if _coconut_match_args_len == 1 else False  #296 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #296 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #296 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #296 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Divide if TYPE_CHECKING or _coconut_type(Divide) is _coconut_type else _coconut_checkable(Divide))):  #296 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Divide and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Divide, 'Divide', 2)  #296 (line in Coconut source)
                            if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[1] == 0):  #296 (line in Coconut source)
                                if not _coconut_match_kwargs:  #296 (line in Coconut source)
                                    _coconut_match_check_0 = True  #296 (line in Coconut source)
                    if _coconut_match_check_0:  #296 (line in Coconut source)

                        return _coconut_tail_call_of(pure)(Left(ErrorObj("Division by zero", 1)))  #296 (line in Coconut source)

            if not _coconut_match_check_0:  #297 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #297 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #297 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #297 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Divide if TYPE_CHECKING or _coconut_type(Divide) is _coconut_type else _coconut_checkable(Divide))):  #297 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Divide and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Divide, 'Divide', 2)  #297 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #297 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_9[0]  #297 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_9[1]  #297 (line in Coconut source)
                                if not _coconut_match_kwargs:  #297 (line in Coconut source)
                                    _coconut_match_check_0 = True  #297 (line in Coconut source)
                    if _coconut_match_check_0:  #297 (line in Coconut source)
                        x = _coconut_match_set_name_x  #297 (line in Coconut source)
                        y = _coconut_match_set_name_y  #297 (line in Coconut source)

                        return _coconut_tail_call_of(pure)(Right(x // y))  #297 (line in Coconut source)

            if not _coconut_match_check_0:  #298 (line in Coconut source)
                if _coconut_match_args_len == 1:  #298 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #298 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Said if TYPE_CHECKING or _coconut_type(Said) is _coconut_type else _coconut_checkable(Said)):  #298 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Said and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, Said, 'Said', 1)  #298 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #298 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_11[0]  #298 (line in Coconut source)
                            if not _coconut_match_kwargs:  #298 (line in Coconut source)
                                _coconut_match_check_0 = True  #298 (line in Coconut source)
                if _coconut_match_check_0:  #298 (line in Coconut source)
                    text = _coconut_match_set_name_text  #298 (line in Coconut source)

                    return _coconut_tail_call_of(liftIO(putMVar(said, text)).__fmap__)(const(Right(())))  #298 (line in Coconut source)

            if not _coconut_match_check_0:  #299 (line in Coconut source)
                if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #299 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Own if TYPE_CHECKING or _coconut_type(Own) is _coconut_type else _coconut_checkable(Own)):  #299 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Own and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Own, 'Own', 1)  #299 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #299 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #299 (line in Coconut source)
                            if not _coconut_match_kwargs:  #299 (line in Coconut source)
                                _coconut_match_check_0 = True  #299 (line in Coconut source)
                if _coconut_match_check_0:  #299 (line in Coconut source)
                    x = _coconut_match_set_name_x  #299 (line in Coconut source)

                    return _coconut_tail_call_of(sendRequest(Own(x + 1), int).__fmap__)(  #299 (line in Coconut source)
                        lambda answer: Right(f"the client says {T.cast(T.Any, answer).x.x}"))  #300 (line in Coconut source)


            if _coconut_match_check_0 is False:  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def respond', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)




    return respond  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #291 (line in Coconut source)


@do  #306 (line in Coconut source)
@_coconut_lazy_annotated  #307 (line in Coconut source)
async def _client() -> JSONRPC[T.Any]:  #307 (line in Coconut source)
    one = await sendRequest(Add(1, 2), int)  #308 (line in Coconut source)
    wrong = await sendRequest(Divide(1, 0), int)  #309 (line in Coconut source)
    several = await sendBatchRequest([Now(), Said("hi"), Add(3, 4), Divide(9, 2)], T.Any)  #310 (line in Coconut source)
    back = await sendRequest(Own(3), str)  #311 (line in Coconut source)
    other = await sendRequest(toJSON({}), int)  #312 (line in Coconut source)
    odd = await sendRequest(Now(), int)  #313 (line in Coconut source)
    return pure(  #314 (line in Coconut source)
        [one, wrong, several, back, other.__fmap__(T.cast(T.Any, ((lambda _coconut_obj: _coconut_obj.x.getErrCode) if TYPE_CHECKING else _coconut.operator.attrgetter("x.getErrCode")))), odd])  #315 (line in Coconut source)



@_coconut_tco  #319 (line in Coconut source)
def _answering_too(client: JSONRPC[T.Any]) -> JSONRPC[T.Any]:  #319 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: withAsync(  #320 (line in Coconut source)
        run(serveRequests(Req, lambda req: pure(Right(req[0] * 10)))), lambda _: run(client)))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answering_too)  #319 (line in Coconut source)


def _free_port() -> int:  #325 (line in Coconut source)
    with socket.socket() as s:  #326 (line in Coconut source)
        s.bind(("127.0.0.1", 0))  #327 (line in Coconut source)
        return s.getsockname()[1]  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_free_port)  #325 (line in Coconut source)


def test_tcp() -> None:  #331 (line in Coconut source)
    port = _free_port()  #332 (line in Coconut source)

    @do  #334 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #335 (line in Coconut source)
    async def run() -> IO[T.Any]:  #335 (line in Coconut source)
        said = await newEmptyMVar  #336 (line in Coconut source)
        server = await forkIO(jsonrpcTCPServer(  #337 (line in Coconut source)
            V2(), False, Just("127.0.0.1"), port, serveRequests(Req, _respond(said))))  #338 (line in Coconut source)
        found = await recovering(  #340 (line in Coconut source)
            (mappend)(constantDelay(20000), limitRetries(200)),  #341 (line in Coconut source)
            [lambda _: Handler(_if_refused),],  #342 (line in Coconut source)
            lambda _: jsonrpcTCPClient(  #343 (line in Coconut source)
                V2(), False, "127.0.0.1", port, _answering_too(_client())))  #344 (line in Coconut source)
        text = await takeMVar(said)  #347 (line in Coconut source)
        await killThread(server)  #348 (line in Coconut source)
        return pure((found, text))  #349 (line in Coconut source)


    found, text = unIO(timeout(60000000, run())).x  #351 (line in Coconut source)
    assert text == "hi", TYPE_CHECKING or _coconut_assert_msg('text == "hi"', 'text', text)  #352 (line in Coconut source)
    assert found == [  #353 (line in Coconut source)
        Just(Right(3)),  #354 (line in Coconut source)
        Just(Left(ErrorObj("Division by zero", 1))),  #355 (line in Coconut source)
        [Just(Right("now")), nothing, Just(Right(7)), Just(Right(4))],  #356 (line in Coconut source)
        Just(Right("the client says 40")),  #357 (line in Coconut source)
        Just(-32601),  #358 (line in Coconut source)
        nothing]  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tcp)  #331 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def _if_refused(_exc: OSError) -> IO[bool]:  #363 (line in Coconut source)
    return _coconut_tail_call_of(pure)(True)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if_refused)  #363 (line in Coconut source)


def test_hanging_up() -> None:  #366 (line in Coconut source)
    """Nobody waits forever for an end that's gone."""  #367 (line in Coconut source)

    def ends(action: JSONRPC[T.Any]) -> T.Any:  #369 (line in Coconut source)
        return unIO(timeout(20000000, runJSONRPCT(  #369 (line in Coconut source)
            V2(), False, sinkNull, yieldMany([b"{}",]), action  #370 (line in Coconut source)
            ))).x  #371 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ends, None, lambda: {"JSONRPC": lambda: JSONRPC, "T": lambda: T})  #369 (line in Coconut source)


    assert ends(sendRequest(Now(), str)) == nothing  #373 (line in Coconut source)
    assert ends(receiveBatchRequest) == nothing and ends(receiveRequest) == nothing  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hanging_up)  #366 (line in Coconut source)


def _session(action: JSONRPC[T.Any], *pieces: bytes) -> (_coconut.typing.Tuple[T.Any, T.List[AnyResponse]]):  #377 (line in Coconut source)
    """What an action results in, and what it sends, when that's all it gets."""  #378 (line in Coconut source)
    got = unIO(newIORef([]))  #379 (line in Coconut source)
    sink = C.mapM_(lambda x: modifyIORef(got, lambda xs: [*xs, x]))  #380 (line in Coconut source)
    result = unIO(timeout(20000000, runJSONRPCT(  #381 (line in Coconut source)
        V2(), False, sink, yieldMany(pieces), action)))  #382 (line in Coconut source)
    return (  #384 (line in Coconut source)
        fromJust(result),  #385 (line in Coconut source)
        [fromJust(decode(AnyResponse, x)) for x in unIO(readIORef(got))])  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_session)  #377 (line in Coconut source)


def test_no_batches() -> None:  #390 (line in Coconut source)
    assert _session(receiveRequest, encode([_REQ, _REQ])) == (  #391 (line in Coconut source)
        nothing, [OrphanError(V2(), errorInvalid(String("not accepting batches"))),])  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_batches)  #390 (line in Coconut source)


def test_answers_after_the_last_request() -> None:  #396 (line in Coconut source)
    requests = [buildRequest(V2(), Add(n, 1), IdInt(n)) for n in range(5)]  #397 (line in Coconut source)
    serve = serveRequests(Req, lambda req: pure(Right(req.x + req.y)))  #398 (line in Coconut source)
    assert _session(serve, *map(encode, requests)) == (  #399 (line in Coconut source)
        (), [Response(V2(), Number(n + 1), IdInt(n)) for n in range(5)])  #400 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_answers_after_the_last_request)  #396 (line in Coconut source)
