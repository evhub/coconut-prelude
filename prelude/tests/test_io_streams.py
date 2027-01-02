#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3c41668e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_io_streams.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of System.IO.Streams, many of which are from io-streams's own tests."""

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



import gzip as _gzip  #3 (line in Coconut source)
import io  #4 (line in Coconut source)
import os  #5 (line in Coconut source)
import socket  #6 (line in Coconut source)
import sys  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
import zlib as _zlib  #9 (line in Coconut source)

import prelude.System.IO.Streams as S  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Internal import DecompressError  #16 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Internal import TruncatedInput  #16 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #17 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #17 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #18 (line in Coconut source)
from prelude.Control.Monad import forM_  #19 (line in Coconut source)
from prelude.Control.Monad import replicateM  #19 (line in Coconut source)
from prelude.Data.Attoparsec.Text import decimal  #20 (line in Coconut source)
from prelude.Data.Attoparsec.Text import endOfInput  #20 (line in Coconut source)
from prelude.Data.Attoparsec.Text import skipSpace  #20 (line in Coconut source)
from prelude.Data.Attoparsec.Text import _coconut_op_U3c_U3f_U3e  #20 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString as AB  #21 (line in Coconut source)
from prelude.Data.ByteString import hPut  #22 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #23 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import flush  #24 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #25 (line in Coconut source)
from prelude.Data.IORef import newIORef  #25 (line in Coconut source)
from prelude.Data.IORef import readIORef  #25 (line in Coconut source)
from prelude.Data.Text.Encoding.Error import lenientDecode  #26 (line in Coconut source)
from prelude.Data.Vector.Mutable import freeze  #27 (line in Coconut source)
from prelude.Network.Socket import Socket  #28 (line in Coconut source)
from prelude.Network.Socket import close  #28 (line in Coconut source)
from prelude.System.IO import AppendMode  #29 (line in Coconut source)
from prelude.System.IO import NoBuffering  #29 (line in Coconut source)
from prelude.System.IO import hClose  #29 (line in Coconut source)
from prelude.System.IO import hGetLine  #29 (line in Coconut source)
from prelude.System.IO.Streams import Generator  #30 (line in Coconut source)
from prelude.System.IO.Streams import InputStream  #30 (line in Coconut source)
from prelude.System.IO.Streams import OutputStream  #30 (line in Coconut source)
from prelude.System.IO.Streams import Match  #30 (line in Coconut source)
from prelude.System.IO.Streams import NoMatch  #30 (line in Coconut source)
from prelude.System.IO.Streams import connect  #30 (line in Coconut source)
from prelude.System.IO.Streams import fromGenerator  #30 (line in Coconut source)
from prelude.System.IO.Streams import fromList  #30 (line in Coconut source)
from prelude.System.IO.Streams import listOutputStream  #30 (line in Coconut source)
from prelude.System.IO.Streams import outputToList  #30 (line in Coconut source)
from prelude.System.IO.Streams import peek  #30 (line in Coconut source)
from prelude.System.IO.Streams import read  #30 (line in Coconut source)
from prelude.System.IO.Streams import toList  #30 (line in Coconut source)
from prelude.System.IO.Streams import unRead  #30 (line in Coconut source)
from prelude.System.IO.Streams import write  #30 (line in Coconut source)
from prelude.System.IO.Streams import writeList  #30 (line in Coconut source)
from prelude.System.IO.Streams import yield_  #30 (line in Coconut source)
from prelude.System.IO.Streams.Attoparsec import ParseException  #49 (line in Coconut source)
import prelude.System.IO.Streams.Attoparsec.ByteString as PB  #50 (line in Coconut source)
import prelude.System.IO.Streams.Attoparsec.Text as PT  #51 (line in Coconut source)
from prelude.System.IO.Streams.Concurrent import chanToInput  #52 (line in Coconut source)
from prelude.System.IO.Streams.Concurrent import concurrentMerge  #52 (line in Coconut source)
from prelude.System.IO.Streams.Concurrent import inputToChan  #52 (line in Coconut source)
from prelude.System.IO.Streams.Concurrent import makeChanPipe  #52 (line in Coconut source)
from prelude.System.IO.Streams.Debug import debugInput  #55 (line in Coconut source)
from prelude.System.IO.Streams.Debug import debugInputBS  #55 (line in Coconut source)
from prelude.System.IO.Streams.Debug import debugOutput  #55 (line in Coconut source)
from prelude.System.IO.Streams.Debug import debugOutputBS  #55 (line in Coconut source)
from prelude.System.IO.Streams.Internal import Consumer  #61 (line in Coconut source)
from prelude.System.IO.Streams.Internal import await_  #61 (line in Coconut source)
from prelude.System.IO.Streams.Internal import fromConsumer  #61 (line in Coconut source)
from prelude.System.Process import waitForProcess  #62 (line in Coconut source)
from prelude.System.Timeout import timeout  #63 (line in Coconut source)
from prelude.tests.helpers import raised  #64 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def through(func: _coconut.typing.Callable[[InputStream[_coconut_typevar_A_0]], IO[InputStream[_coconut_typevar_B_0]]], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_B_0]:  #67 (line in Coconut source)
    """What a function of an input stream makes of some values."""  #68 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(fromList(xs).__bind__(func).__bind__(toList))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #67 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def into(func: _coconut.typing.Callable[[OutputStream[_coconut_typevar_B_1]], IO[OutputStream[_coconut_typevar_A_1]]], xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_B_1]:  #72 (line in Coconut source)
    """What a function of an output stream makes of some values."""  #73 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(outputToList(lambda out: func(out).__bind__(  #74 (line in Coconut source)
        lambda ours: fromList(xs).__bind__(lambda stream: connect(stream, ours)))))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(into)  #72 (line in Coconut source)


def test_pushing_back():  #79 (line in Coconut source)
    @do  #80 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #81 (line in Coconut source)
    async def program() -> IO[T.Any]:  #81 (line in Coconut source)
        stream = await fromList([1, 2, 3])  #82 (line in Coconut source)
        at_first = await S.atEOF(stream)  #83 (line in Coconut source)
        one = await peek(stream)  #84 (line in Coconut source)
        same = await peek(stream)  #85 (line in Coconut source)
        await unRead(7, stream)  #86 (line in Coconut source)
        seven = await peek(stream)  #87 (line in Coconut source)
        rest = await toList(stream)  #88 (line in Coconut source)
        gone = await peek(stream)  #89 (line in Coconut source)
        ended = await S.atEOF(stream)  #90 (line in Coconut source)
        await unRead(8, stream)  #91 (line in Coconut source)
        again = await toList(stream)  #92 (line in Coconut source)
        return pure((at_first, one, same, seven, rest, gone, ended, again))  #93 (line in Coconut source)


    assert unIO(program()) == (  #95 (line in Coconut source)
        False, Just(1), Just(1), Just(7), [7, 1, 2, 3], nothing, True, [8,])  #96 (line in Coconut source)



def test_making_streams():  #100 (line in Coconut source)
    ones = unIO(S.makeInputStream(IO(lambda: Just(1))))  #101 (line in Coconut source)
    assert [unIO(read(ones)), unIO(unRead(7, ones)), unIO(read(ones)), unIO(read(ones))] == [  #102 (line in Coconut source)
        Just(1), (), Just(7), Just(1)]  #103 (line in Coconut source)
    assert unIO(S.nullInput().__bind__(lambda s: replicateM(3, read(s)))) == [nothing,] * 3  #105 (line in Coconut source)

    @do  #107 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #108 (line in Coconut source)
    async def ends_once() -> IO[T.Any]:  #108 (line in Coconut source)
        ref = await newIORef(0)  #109 (line in Coconut source)
        source = await S.makeInputStream(  #110 (line in Coconut source)
            modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).__fmap__(const(nothing)))  #111 (line in Coconut source)
        await replicateM(3, read(source))  #113 (line in Coconut source)
        sink = await S.makeOutputStream(lambda _: modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ()))))  #114 (line in Coconut source)
        await write(Just(1), sink)  #115 (line in Coconut source)
        await write(nothing, sink)  #116 (line in Coconut source)
        await write(nothing, sink)  #117 (line in Coconut source)
        await write(Just(1), sink)  #118 (line in Coconut source)
        return pure(await readIORef(ref))  #119 (line in Coconut source)


    assert unIO(ends_once()) == 21  #121 (line in Coconut source)

    @do  #123 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #124 (line in Coconut source)
    async def joined() -> IO[T.Any]:  #124 (line in Coconut source)
        first, second = await fromList([1, 2, 3]), await fromList([5, 6])  #125 (line in Coconut source)
        both = await S.appendInputStream(first, second)  #126 (line in Coconut source)
        return pure(await toList(both))  #127 (line in Coconut source)


    assert unIO(joined()) == [1, 2, 3, 5, 6]  #129 (line in Coconut source)
    assert unIO(S.concatInputStreams([]).__bind__(toList)) == []  #130 (line in Coconut source)
    assert through(S.lockingInputStream, [1, 2]) == [1, 2]  #131 (line in Coconut source)
    assert into(S.lockingOutputStream, [1, 2]) == [1, 2]  #132 (line in Coconut source)



def test_long_streams():  #135 (line in Coconut source)
    n = 20000  #136 (line in Coconut source)
    assert (  #137 (line in Coconut source)
        unIO(fromList(range(n)).__bind__(_coconut_partial(S.map, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))).__bind__(_coconut_partial(S.fold, (_coconut.operator.add), 0)))  #138 (line in Coconut source)
        == n * (n + 1) // 2)  #139 (line in Coconut source)
    assert through(_coconut_partial(S.filter, (_coconut_complex_partial(_coconut.operator.eq, {1: n - 1}, 2, ()))), range(n)) == [n - 1,]  #141 (line in Coconut source)
    assert through(_coconut_partial(S.drop, n - 1), range(n)) == [n - 1,]  #142 (line in Coconut source)
    assert unIO(S.concatInputStreams([unIO(S.nullInput()),] * n).__bind__(toList)) == []  #143 (line in Coconut source)
    assert through(S.concatLists, [[],] * n) == []  #144 (line in Coconut source)



def test_generators():  #147 (line in Coconut source)
    @do  #148 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "Generator": lambda: not TYPE_CHECKING and Generator, "Unit": lambda: not TYPE_CHECKING and Unit})  #149 (line in Coconut source)
    async def countdown(n: int) -> Generator[int, Unit]:  #149 (line in Coconut source)
        if n <= 0:  #150 (line in Coconut source)
            return pure(())  #151 (line in Coconut source)
        await yield_(n)  #152 (line in Coconut source)
        return countdown(n - 1)  #153 (line in Coconut source)


    @do  #155 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "Generator": lambda: not TYPE_CHECKING and Generator, "int": lambda: not TYPE_CHECKING and int, "Unit": lambda: not TYPE_CHECKING and Unit})  #156 (line in Coconut source)
    async def two(log: T.Any) -> Generator[int, Unit]:  #156 (line in Coconut source)
        await yield_(1)  #157 (line in Coconut source)
        await liftIO(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #158 (line in Coconut source)
        await countdown(2)  #159 (line in Coconut source)
        return yield_(3)  #160 (line in Coconut source)


    log = unIO(newIORef(0))  #162 (line in Coconut source)
    stream = unIO(fromGenerator(two(log)))  #163 (line in Coconut source)
    assert unIO(read(stream)) == Just(1)  #164 (line in Coconut source)
    assert unIO(readIORef(log)) == 0  #165 (line in Coconut source)
    assert unIO(toList(stream)) == [2, 1, 3]  #166 (line in Coconut source)
    assert unIO(readIORef(log)) == 1  #167 (line in Coconut source)
    assert unIO(read(stream)) == nothing  #168 (line in Coconut source)
    assert unIO(fromGenerator(countdown(5000)).__bind__(toList)) == list(  #169 (line in Coconut source)
        range(5000, 0, -1))  #170 (line in Coconut source)
    assert unIO(fromGenerator(Generator.__pure__(1)).__bind__(toList)) == []  #172 (line in Coconut source)
    assert unIO(fromGenerator(countdown(2).__fmap__(const(1))).__bind__(toList)) == [  #173 (line in Coconut source)
        2,  #174 (line in Coconut source)
        1]  #175 (line in Coconut source)



def test_consumers():  #179 (line in Coconut source)
    @do  #180 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "Consumer": lambda: not TYPE_CHECKING and Consumer, "int": lambda: not TYPE_CHECKING and int, "Unit": lambda: not TYPE_CHECKING and Unit})  #181 (line in Coconut source)
    async def adding(ref: T.Any) -> Consumer[int, Unit]:  #181 (line in Coconut source)
        _coconut_case_match_to_0 = await await_  #182 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #183 (line in Coconut source)
        if TYPE_CHECKING:  #183 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #183 (line in Coconut source)
            x = _coconut.unmatched  #183 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #183 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #183 (line in Coconut source)
                _coconut_case_match_check_0 = True  #183 (line in Coconut source)
        if _coconut_case_match_check_0:  #183 (line in Coconut source)
            x = _coconut_match_set_name_x  #183 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #183 (line in Coconut source)
            await liftIO(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))))  #184 (line in Coconut source)
            return adding(ref)  #185 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #186 (line in Coconut source)
            return liftIO(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))  #187 (line in Coconut source)


    @do  #189 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #190 (line in Coconut source)
    async def program() -> IO[T.Any]:  #190 (line in Coconut source)
        ref = await newIORef(0)  #191 (line in Coconut source)
        sink = await fromConsumer(adding(ref))  #192 (line in Coconut source)
        await writeList(range(11), sink)  #193 (line in Coconut source)
        before = await readIORef(ref)  #194 (line in Coconut source)
        await write(nothing, sink)  #195 (line in Coconut source)
        await write(Just(2), sink)  #196 (line in Coconut source)
        done = await fromConsumer(Consumer.__pure__(()))  #197 (line in Coconut source)
        await writeList([1, 2], done)  #198 (line in Coconut source)
        return pure((before, await readIORef(ref)))  #199 (line in Coconut source)


    assert unIO(program()) == (55, 550)  #201 (line in Coconut source)



def test_folds():  #204 (line in Coconut source)
    plus = lambda a, b: IO(lambda: a + b)  #205 (line in Coconut source)

    @do  #207 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #208 (line in Coconut source)
    async def program() -> IO[T.Any]:  #208 (line in Coconut source)
        sink, total = await S.outputFoldM(plus, 0, await S.nullOutput())  #209 (line in Coconut source)
        await writeList([1, 2, 3], sink)  #210 (line in Coconut source)
        first = await total  #211 (line in Coconut source)
        await writeList([4, 5], sink)  #212 (line in Coconut source)
        second = await total  #213 (line in Coconut source)
        source, seen = await S.inputFoldM(plus, 0, await fromList([1, 2, 3]))  #214 (line in Coconut source)
        await read(source)  #215 (line in Coconut source)
        third = await seen  #216 (line in Coconut source)
        await toList(source)  #217 (line in Coconut source)
        return pure((first, second, third, await seen))  #218 (line in Coconut source)


    assert unIO(program()) == (6, 9, 1, 5)  #220 (line in Coconut source)
    numbers = lambda: unIO(fromList(range(1, 11)))  #221 (line in Coconut source)
    assert unIO(S.foldM(plus, 0, numbers())) == 55  #222 (line in Coconut source)
    assert unIO(S.fold_((_coconut.operator.add), 0, str, numbers())) == "55"  #223 (line in Coconut source)
    assert unIO(S.foldM_(plus, IO(lambda: 1), lambda x: IO(lambda: str(x)), numbers())) == "56"  #224 (line in Coconut source)
    rest = numbers()  #225 (line in Coconut source)
    assert unIO(S.any((_coconut_complex_partial(_coconut.operator.gt, {1: 3}, 2, ())), rest)) and unIO(toList(rest)) == [5, 6, 7, 8, 9, 10]  #226 (line in Coconut source)
    assert not unIO(S.any((_coconut_complex_partial(_coconut.operator.gt, {1: 10}, 2, ())), numbers()))  #227 (line in Coconut source)
    assert unIO(S.all((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), numbers())) and not unIO(S.all((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), numbers()))  #228 (line in Coconut source)
    assert [unIO(S.maximum(numbers())), unIO(S.minimum(numbers()))] == [  #229 (line in Coconut source)
        Just(10),  #230 (line in Coconut source)
        Just(1)]  #231 (line in Coconut source)
    assert unIO(S.nullInput().__bind__(S.maximum)) == nothing  #233 (line in Coconut source)
    assert (  #234 (line in Coconut source)
        unIO(  #235 (line in Coconut source)
            S.unfoldM(  #236 (line in Coconut source)
                (lambda n: IO(lambda: Just((n, n + 1)) if n < 4 else nothing)), 0  #237 (line in Coconut source)
            ).__bind__(toList))  #238 (line in Coconut source)
        == [0, 1, 2, 3])  #240 (line in Coconut source)
    assert unIO(((lambda s: S.skipToEof(s).__bind__(lambda _: read(s))))(numbers())) == nothing  #242 (line in Coconut source)



@_coconut_tco  #245 (line in Coconut source)
def odd_square(x: int) -> Maybe[int]:  #245 (line in Coconut source)
    if x % 2:  #245 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x * x)  #245 (line in Coconut source)
    return nothing  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(odd_square)  #245 (line in Coconut source)


def test_changing_input():  #248 (line in Coconut source)
    assert through(_coconut_partial(S.map, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [1, 2, 3]) == [2, 3, 4]  #249 (line in Coconut source)
    assert through(_coconut_lambda_partial(S.mapM, lambda x: IO(lambda: x + 1)), [1, 2, 3]) == [2, 3, 4]  #250 (line in Coconut source)
    assert through(_coconut_partial(S.mapMaybe, odd_square), [1, 2, 3]) == [1, 9]  #251 (line in Coconut source)
    no_numbers: T.Any = ()  #252 (line in Coconut source)
    log = unIO(newIORef(no_numbers))  #253 (line in Coconut source)
    assert through(_coconut_lambda_partial(S.mapM_, lambda x: modifyIORef(log, lambda xs: (*xs, x))), [1, 2]) == [1, 2]  #254 (line in Coconut source)
    assert unIO(readIORef(log)) == (1, 2)  #255 (line in Coconut source)

    @do  #257 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #258 (line in Coconut source)
    async def program() -> IO[T.Any]:  #258 (line in Coconut source)
        numbers = await fromList(range(1, 11))  #259 (line in Coconut source)
        even = await S.filter(lambda x: x % 2 == 0, numbers)  #260 (line in Coconut source)
        two = await read(even)  #261 (line in Coconut source)
        await unRead(3, even)  #262 (line in Coconut source)
        three = await peek(numbers)  #263 (line in Coconut source)
        # (what's put back has to pass too, as in Haskell)
        rest = await toList(even)  #265 (line in Coconut source)
        await unRead(20, even)  #266 (line in Coconut source)
        return pure((two, three, rest, await toList(even)))  #267 (line in Coconut source)


    assert unIO(program()) == (Just(2), Just(3), [4, 6, 8, 10], [20,])  #269 (line in Coconut source)



def test_take_and_drop():  #272 (line in Coconut source)
    assert [through(_coconut_partial(S.take, n), [1, 2, 3]) for n in range(5)] == [  #273 (line in Coconut source)
        [1, 2, 3][:n] for n in range(5)]  #274 (line in Coconut source)
    assert [through(_coconut_partial(S.drop, n), [1, 2, 3]) for n in range(5)] == [  #276 (line in Coconut source)
        [1, 2, 3][n:] for n in range(5)]  #277 (line in Coconut source)

    @do  #280 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #281 (line in Coconut source)
    async def putting_back(some: T.Any) -> IO[T.Any]:  #281 (line in Coconut source)
        numbers = await fromList([1, 2, 3])  #282 (line in Coconut source)
        ours = await some(numbers)  #283 (line in Coconut source)
        await read(ours)  #284 (line in Coconut source)
        await unRead(0, ours)  #285 (line in Coconut source)
        below = await peek(numbers)  #286 (line in Coconut source)
        rest = await toList(ours)  #287 (line in Coconut source)
        await unRead(7, ours)  #288 (line in Coconut source)
        return pure((below, rest, await peek(numbers), await toList(ours)))  #289 (line in Coconut source)


    assert unIO(putting_back(_coconut_partial(S.take, 2))) == (Just(0), [0, 2], Just(7), [7,])  #291 (line in Coconut source)
    assert unIO(putting_back(_coconut_partial(S.drop, 1))) == (Just(0), [0, 3], Just(7), [7,])  #292 (line in Coconut source)

    @do  #294 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #295 (line in Coconut source)
    async def dropping_again() -> IO[T.Any]:  #295 (line in Coconut source)
        ours = await S.drop(1, await fromList([1, 2, 3]))  #296 (line in Coconut source)
        await read(ours)  #297 (line in Coconut source)
        await writeAll([2, 1, 0], ours)  #298 (line in Coconut source)
        return pure(await toList(ours))  #299 (line in Coconut source)


    assert unIO(dropping_again()) == [2, 3]  #301 (line in Coconut source)
    slow = unIO(S.makeInputStream(threadDelay(20000000).__fmap__(const(nothing))))  #302 (line in Coconut source)
    assert unIO(timeout(5000000, S.take(0, slow).__bind__(toList))) == Just([])  #303 (line in Coconut source)



@_coconut_tco  #306 (line in Coconut source)
def writeAll(xs: T.Any, stream: T.Any) -> IO[T.Any]:  #306 (line in Coconut source)
    return _coconut_tail_call_of(forM_)(xs, _coconut_complex_partial(unRead, {1: stream}, 2, ()))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeAll)  #306 (line in Coconut source)


def test_changing_output():  #309 (line in Coconut source)
    assert into(_coconut_partial(S.contramap, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [1, 2, 3]) == [2, 3, 4]  #310 (line in Coconut source)
    assert into(_coconut_lambda_partial(S.contramapM, lambda x: IO(lambda: x + 1)), [1, 2, 3]) == [2, 3, 4]  #311 (line in Coconut source)
    assert into(_coconut_partial(S.contramapMaybe, odd_square), [1, 2, 3]) == [1, 9]  #312 (line in Coconut source)
    assert into(_coconut_lambda_partial(S.filterOutput, lambda x: x % 2 == 0), range(1, 7)) == [2, 4, 6]  #313 (line in Coconut source)
    assert into(_coconut_lambda_partial(S.filterOutputM, lambda x: IO(lambda: x > 4)), range(1, 7)) == [5, 6]  #314 (line in Coconut source)
    assert into(_coconut_partial(S.intersperse, 0), [1, 2, 3]) == [1, 0, 2, 0, 3]  #315 (line in Coconut source)
    assert [into(_coconut_partial(S.give, n), range(1, 5)) for n in range(6)] == [  #316 (line in Coconut source)
        list(range(1, 5))[:n] for n in range(6)]  #317 (line in Coconut source)
    assert [into(_coconut_partial(S.ignore, n), range(1, 5)) for n in range(6)] == [  #319 (line in Coconut source)
        list(range(1, 5))[n:] for n in range(6)]  #320 (line in Coconut source)
    log = unIO(newIORef(0))  #322 (line in Coconut source)
    assert into(_coconut_lambda_partial(S.contramapM_, lambda x: modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))), [1, 2, 3]) == [1, 2, 3]  #323 (line in Coconut source)
    assert unIO(readIORef(log)) == 6  #324 (line in Coconut source)

    @do  #326 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #327 (line in Coconut source)
    async def ignoring() -> IO[T.Any]:  #327 (line in Coconut source)
        sink, written = await listOutputStream()  #328 (line in Coconut source)
        open_still = await S.ignoreEof(sink)  #329 (line in Coconut source)
        await write(nothing, open_still)  #330 (line in Coconut source)
        await write(Just(1), open_still)  #331 (line in Coconut source)
        return pure(await written)  #332 (line in Coconut source)


    assert unIO(ignoring()) == [1,]  #334 (line in Coconut source)



def test_at_the_end():  #337 (line in Coconut source)
    @do  #338 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #339 (line in Coconut source)
    async def program() -> IO[T.Any]:  #339 (line in Coconut source)
        ended = await newIORef(0)  #340 (line in Coconut source)
        source = await fromList([1, 2]).__bind__(  #341 (line in Coconut source)
            _coconut_partial(S.atEndOfInput, modifyIORef(ended, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))  #342 (line in Coconut source)
        first = await toList(source)  #344 (line in Coconut source)
        count_in = await readIORef(ended)  #345 (line in Coconut source)
        sink, written = await listOutputStream()  #346 (line in Coconut source)
        ours = await S.atEndOfOutput(modifyIORef(ended, (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ()))), sink)  #347 (line in Coconut source)
        await write(Just(3), ours)  #348 (line in Coconut source)
        before = await readIORef(ended)  #349 (line in Coconut source)
        await write(nothing, ours)  #350 (line in Coconut source)
        await write(nothing, ours)  #351 (line in Coconut source)
        return pure((first, count_in, before, await readIORef(ended), await written))  #352 (line in Coconut source)


    assert unIO(program()) == ([1, 2], 1, 1, 11, [3,])  #354 (line in Coconut source)



def test_zips():  #357 (line in Coconut source)
    @do  #358 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #359 (line in Coconut source)
    async def zipped(xs: T.Any, ys: T.Any) -> IO[T.Any]:  #359 (line in Coconut source)
        first, second = await fromList(xs), await fromList(ys)  #360 (line in Coconut source)
        both = await toList(await S.zip(first, second))  #361 (line in Coconut source)
        return pure((both, await read(first), await read(second)))  #362 (line in Coconut source)


    assert unIO(zipped([1, 2, 3], [4, 5])) == ([(1, 4), (2, 5)], Just(3), nothing)  #364 (line in Coconut source)
    assert unIO(zipped([1, 2], [4, 5, 6])) == ([(1, 4), (2, 5)], nothing, Just(6))  #365 (line in Coconut source)

    @do  #367 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #368 (line in Coconut source)
    async def added() -> IO[T.Any]:  #368 (line in Coconut source)
        return pure(  #369 (line in Coconut source)
            await toList(  #370 (line in Coconut source)
                await S.zipWith((_coconut.operator.add), await fromList([1, 2]), await fromList([3, 4]))))  #371 (line in Coconut source)


    assert unIO(added()) == [4, 6]  #375 (line in Coconut source)

    @do  #377 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"bool": lambda: not TYPE_CHECKING and bool, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #378 (line in Coconut source)
    async def unzipped(second_first: bool) -> IO[T.Any]:  #378 (line in Coconut source)
        first, second = await S.unzip(await fromList([(1, "a"), (2, "b")]))  #379 (line in Coconut source)
        if second_first:  #380 (line in Coconut source)
            letters = await toList(second)  #381 (line in Coconut source)
            return pure(  #382 (line in Coconut source)
                (await toList(first), letters, await read(first), await read(second)))  #383 (line in Coconut source)
        else:  #385 (line in Coconut source)
            numbers = await toList(first)  #386 (line in Coconut source)
            return pure(  #387 (line in Coconut source)
                (numbers, await toList(second), await read(first), await read(second)))  #388 (line in Coconut source)


    assert (  #391 (line in Coconut source)
        [unIO(unzipped(b)) for b in [True, False]]  #392 (line in Coconut source)
        == [([1, 2], ["a", "b"], nothing, nothing),] * 2)  #393 (line in Coconut source)

    @do  #396 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #397 (line in Coconut source)
    async def contraunzipped() -> IO[T.Any]:  #397 (line in Coconut source)
        first, firsts = await listOutputStream()  #398 (line in Coconut source)
        second, seconds = await listOutputStream()  #399 (line in Coconut source)
        await writeList([(1, "a"), (2, "b")], await S.contraunzip(first, second))  #400 (line in Coconut source)
        return pure((await firsts, await seconds))  #401 (line in Coconut source)


    assert unIO(contraunzipped()) == ([1, 2], ["a", "b"])  #403 (line in Coconut source)



def test_lists():  #406 (line in Coconut source)
    assert through(_coconut_partial(S.chunkList, 2), range(5)) == [[0, 1], [2, 3], [4,]]  #407 (line in Coconut source)
    assert through(_coconut_partial(S.chunkList, 2), range(4)) == [[0, 1], [2, 3]]  #408 (line in Coconut source)
    assert raised(lambda: S.chunkList(0, unIO(S.nullInput()))) is not None  #409 (line in Coconut source)
    assert through(_coconut_lambda_partial(S.chunkListWith, lambda x, n: x == 0 or n == 3), [1, 0, 1, 2, 3, 4]) == [  #410 (line in Coconut source)
        [1, 0],  #411 (line in Coconut source)
        [1, 2, 3],  #412 (line in Coconut source)
        [4,]]  #413 (line in Coconut source)
    assert through(S.concatLists, [[1, 2], [], [3,]]) == [1, 2, 3]  #415 (line in Coconut source)

    @do  #417 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #418 (line in Coconut source)
    async def twice() -> IO[T.Any]:  #418 (line in Coconut source)
        sink, written = await listOutputStream()  #419 (line in Coconut source)
        await writeList([1, 2], sink)  #420 (line in Coconut source)
        first = await written  #421 (line in Coconut source)
        await writeList([], sink)  #422 (line in Coconut source)
        await writeList([3,], sink)  #423 (line in Coconut source)
        return pure((first, await written))  #424 (line in Coconut source)


    assert unIO(twice()) == ([1, 2], [3,])  #426 (line in Coconut source)
    assert unIO(writeList([], unIO(S.nullOutput()))) == ()  #427 (line in Coconut source)



def test_vectors():  #430 (line in Coconut source)
    assert unIO(S.fromVector((1, 2)).__bind__(S.toVector)) == (1, 2)  #431 (line in Coconut source)
    assert unIO(S.fromVector((1, 2)).__bind__(S.toMutableVector).__bind__(freeze)) == (  #432 (line in Coconut source)
        1,  #433 (line in Coconut source)
        2)  #434 (line in Coconut source)
    assert through(_coconut_partial(S.chunkVector, 2), range(3)) == [(0, 1), (2,)]  #436 (line in Coconut source)
    assert unIO(S.outputToVector(_coconut_partial(S.writeVector, (1, 2)))) == (1, 2)  #437 (line in Coconut source)
    assert unIO(S.outputToMutableVector(_coconut_partial(S.writeVector, (1, 2))).__bind__(freeze)) == (  #438 (line in Coconut source)
        1,  #439 (line in Coconut source)
        2)  #440 (line in Coconut source)
    sink, written = unIO(S.vectorOutputStream())  #442 (line in Coconut source)
    unIO(S.writeVector((3,), sink))  #443 (line in Coconut source)
    assert unIO(written) == (3,)  #444 (line in Coconut source)
    mutable, elements = unIO(S.mutableVectorOutputStream())  #445 (line in Coconut source)
    unIO(S.writeVector((3,), mutable))  #446 (line in Coconut source)
    assert unIO(elements.__bind__(freeze)) == (3,)  #447 (line in Coconut source)



def splits(bs: bytes) -> T.List[T.List[bytes]]:  #450 (line in Coconut source)
    """Some bytes in pieces of each size, and with empty pieces."""  #451 (line in Coconut source)
    return [[bs[i:i + n] for i in range(0, len(bs), n)] for n in range(1, len(bs) + 1)] + [  #452 (line in Coconut source)
        [b"", bs[:3], b"", bs[3:], b""],]  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splits)  #450 (line in Coconut source)


text = b"the quick  brown\nfox \n\njumps"  #457 (line in Coconut source)


def test_counting_bytes():  #460 (line in Coconut source)
    @do  #461 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #462 (line in Coconut source)
    async def counted() -> IO[T.Any]:  #462 (line in Coconut source)
        source = await fromList([b"testing ", b"1, ", b"2, ", b"3"])  #463 (line in Coconut source)
        ours, count_bytes = await S.countInput(source)  #464 (line in Coconut source)
        await read(ours)  #465 (line in Coconut source)
        await unRead(b"0, ", ours)  #466 (line in Coconut source)
        first = await count_bytes  #467 (line in Coconut source)
        below = await peek(source)  #468 (line in Coconut source)
        rest = await toList(ours)  #469 (line in Coconut source)
        return pure((first, below, b"".join(rest), await count_bytes))  #470 (line in Coconut source)


    assert unIO(counted()) == (5, Just(b"0, "), b"0, 1, 2, 3", 15)  #472 (line in Coconut source)

    @do  #474 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #475 (line in Coconut source)
    async def written() -> IO[T.Any]:  #475 (line in Coconut source)
        ours, count_bytes = await S.countOutput(await S.nullOutput())  #476 (line in Coconut source)
        await writeList([b"abc", b"de"], ours)  #477 (line in Coconut source)
        return pure((await count_bytes, await count_bytes))  #478 (line in Coconut source)


    assert unIO(written()) == (5, 0)  #480 (line in Coconut source)



def test_taking_bytes():  #483 (line in Coconut source)
    def taken(func: T.Any, pieces: _coconut.typing.Sequence[bytes]) -> T.Any:  #484 (line in Coconut source)
        source = unIO(fromList(pieces))  #485 (line in Coconut source)
        ours = unIO(func(source).__bind__(toList))  #486 (line in Coconut source)
        return (b"".join(ours), b"".join(unIO(toList(source))))  #487 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(taken, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #484 (line in Coconut source)


    assert all(  #489 (line in Coconut source)
        (taken(_coconut_partial(func, 4), pieces) == (text[:4], text[4:])  #490 (line in Coconut source)
        for func in [S.takeBytes, S.takeExactly]  #491 (line in Coconut source)
        for pieces in splits(text)))  #492 (line in Coconut source)
    assert taken(_coconut_partial(S.takeBytes, 100), [b"ab", b"c"]) == (b"abc", b"")  #494 (line in Coconut source)
    assert (  #495 (line in Coconut source)
        (isinstance)(  #497 (line in Coconut source)
        raised(lambda: through(_coconut_partial(S.takeExactly, 7), [b"one", b"two"])),  #496 (line in Coconut source)
        S.ReadTooShortException))  #497 (line in Coconut source)
    assert (  #499 (line in Coconut source)
        str(raised(lambda: through(_coconut_partial(S.takeExactly, 7), [b"one",])))  #500 (line in Coconut source)
        == "Short read, expected 7 bytes")  #501 (line in Coconut source)
    assert all(  #503 (line in Coconut source)
        ((isinstance)(  #506 (line in Coconut source)
        raised(  #504 (line in Coconut source)
            lambda: through(_coconut_partial(S.throwIfProducesMoreThan, 4), pieces)),  #505 (line in Coconut source)
        S.TooManyBytesReadException)  #506 (line in Coconut source)
        and through(_coconut_partial(S.throwIfProducesMoreThan, len(text)), pieces) == pieces  #507 (line in Coconut source)
        for pieces in splits(text)))  #508 (line in Coconut source)
    limited = unIO(  #510 (line in Coconut source)
        fromList([b"lo", b"ngstring"]).__bind__(_coconut_partial(S.throwIfProducesMoreThan, 4)))  #511 (line in Coconut source)
    assert unIO(S.readExactly(4, limited)) == b"long"  #513 (line in Coconut source)
    assert through(_coconut_partial(S.throwIfProducesMoreThan, 2), [b"ok", b"", b""]) == [b"ok", b"", b""]  #514 (line in Coconut source)



def test_reading_bytes():  #517 (line in Coconut source)
    def exactly(pieces: _coconut.typing.Sequence[bytes]) -> T.Any:  #518 (line in Coconut source)
        source = unIO(fromList(pieces))  #519 (line in Coconut source)
        return (unIO(S.readExactly(5, source)), b"".join(unIO(toList(source))))  #520 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(exactly, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "T": lambda: T})  #518 (line in Coconut source)


    assert all((exactly(pieces) == (text[:5], text[5:]) for pieces in splits(text)))  #522 (line in Coconut source)
    assert (  #523 (line in Coconut source)
        (isinstance)(  #525 (line in Coconut source)
        raised(lambda: unIO(fromList([b"ab",]).__bind__(_coconut_partial(S.readExactly, 3)))),  #524 (line in Coconut source)
        S.ReadTooShortException))  #525 (line in Coconut source)

    def while_letters(pieces: _coconut.typing.Sequence[bytes]) -> T.Any:  #528 (line in Coconut source)
        source = unIO(fromList(pieces))  #529 (line in Coconut source)
        return (  #530 (line in Coconut source)
            unIO(S.takeBytesWhile(str.isalpha, source)),  #531 (line in Coconut source)
            b"".join(unIO(toList(source))))  #532 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(while_letters, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "T": lambda: T})  #528 (line in Coconut source)


    assert all(  #535 (line in Coconut source)
        (while_letters(pieces) == (Just(b"the"), text[3:]) for pieces in splits(text)))  #536 (line in Coconut source)
    assert while_letters([]) == (nothing, b"")  #538 (line in Coconut source)
    assert while_letters([b"ab",]) == (Just(b"ab"), b"")  #539 (line in Coconut source)
    assert while_letters([b"1",]) == (Just(b""), b"1")  #540 (line in Coconut source)



def test_splitting():  #543 (line in Coconut source)
    assert all((through(S.lines, pieces) == text.split(b"\n") for pieces in splits(text)))  #544 (line in Coconut source)
    assert all((through(S.words, pieces) == text.split() for pieces in splits(text)))  #545 (line in Coconut source)
    assert through(S.lines, [b"a\n", b"b\n"]) == [b"a", b"b"]  #546 (line in Coconut source)
    assert through(S.lines, []) == through(S.lines, [b"",]) == []  #547 (line in Coconut source)
    assert through(S.words, ["voilà tout".encode(),]) == ["voilà".encode(), b"tout"]  #548 (line in Coconut source)
    assert through(_coconut_partial(S.splitOn, (_coconut_complex_partial(_coconut.operator.eq, {1: ","}, 2, ()))), [b"a,,b,",]) == [b"a", b"", b"b"]  #549 (line in Coconut source)
    assert b"".join(into(S.unlines, [b"a", b"b"])) == b"a\nb\n"  #550 (line in Coconut source)
    assert b"".join(into(S.unwords, [b"a", b"b"])) == b"a b"  #551 (line in Coconut source)



def test_giving_bytes():  #554 (line in Coconut source)
    assert all(  #555 (line in Coconut source)
        (b"".join(into(_coconut_partial(S.giveBytes, 4), pieces)) == text[:4] for pieces in splits(text)))  #556 (line in Coconut source)
    assert all(  #558 (line in Coconut source)
        (into(_coconut_partial(S.giveExactly, len(text)), pieces) == pieces for pieces in splits(text)))  #559 (line in Coconut source)
    assert [type(raised(lambda: into(_coconut_partial(S.giveExactly, n), [b"ok",]))) for n in [1, 2, 3]] == [  #561 (line in Coconut source)
        S.TooManyBytesWrittenException, type(None), S.TooFewBytesWrittenException]  #562 (line in Coconut source)
    assert into(_coconut_partial(S.throwIfConsumesMoreThan, 2), [b"ok",]) == [b"ok",]  #564 (line in Coconut source)
    assert (  #565 (line in Coconut source)
        (isinstance)(  #567 (line in Coconut source)
        raised(lambda: into(_coconut_partial(S.throwIfConsumesMoreThan, 1), [b"ok",])),  #566 (line in Coconut source)
        S.TooManyBytesWrittenException))  #567 (line in Coconut source)
    long = bytes(100000)  #569 (line in Coconut source)
    assert (  #570 (line in Coconut source)
        ((lambda xs: (len(xs), b"".join(xs))))(  #572 (line in Coconut source)
        unIO(S.fromLazyByteString(long).__bind__(toList)))  #571 (line in Coconut source)
        == (4, long))  #573 (line in Coconut source)
    assert b"".join(unIO(outputToList(_coconut_partial(S.writeLazyByteString, long)))) == long  #575 (line in Coconut source)
    assert unIO(S.fromByteString(b"ab").__bind__(toList)) == [b"ab",]  #576 (line in Coconut source)



def test_too_slow():  #579 (line in Coconut source)
    @do  #580 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #581 (line in Coconut source)
    async def program(pause: int) -> IO[T.Any]:  #581 (line in Coconut source)
        bumps = await newIORef(0)  #582 (line in Coconut source)
        source = await S.throwIfTooSlow(  #583 (line in Coconut source)
            modifyIORef(bumps, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), 10000, -1, await fromList([b"ab", b"cd"]))  #584 (line in Coconut source)
        await threadDelay(pause)  #586 (line in Coconut source)
        await read(source)  #587 (line in Coconut source)
        return pure(await readIORef(bumps))  #588 (line in Coconut source)


    assert (isinstance)(raised(lambda: unIO(program(50000))), S.RateTooSlowException)  #590 (line in Coconut source)
    fast = unIO(fromList([b"ab",] * 3).__bind__(_coconut_lambda_partial(S.throwIfTooSlow, IO(lambda: ()), 10, 2)))  #591 (line in Coconut source)
    assert unIO(toList(fast)) == [b"ab",] * 3  #592 (line in Coconut source)



def test_search():  #595 (line in Coconut source)
    def joined(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #596 (line in Coconut source)
        def _coconut_where_add_0(done: T.Any, x: T.Any) -> T.Any:  #596 (line in Coconut source)
            return ([*done[:-1], NoMatch(done[-1].between + x.between)]  #598 (line in Coconut source)
                if done and (isinstance)(done[-1], NoMatch) and (isinstance)(x, NoMatch)  #599 (line in Coconut source)
                else [*done, x])  #600 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_add_0, None, lambda: {"T": lambda: T})  #597 (line in Coconut source)


        return reduce(_coconut_where_add_0, xs, [])  #596 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(joined, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #596 (line in Coconut source)


    a, b = Match(b"ab"), NoMatch  #603 (line in Coconut source)
    cases = [  #604 (line in Coconut source)
        (b"ab", b"xxabyababaz", [b(b"xx"), a, b(b"y"), a, a, b(b"az")]),  #605 (line in Coconut source)
        (b"ab", b"aaab", [b(b"aa"), a]),  #606 (line in Coconut source)
        (b"ab", b"ccccc", [b(b"ccccc"),]),  #607 (line in Coconut source)
        (b"aab", b"aaaab-aab", [b(b"aa"), Match(b"aab"), b(b"-"), Match(b"aab")])]  #608 (line in Coconut source)
    assert all(  #610 (line in Coconut source)
        (joined(through(_coconut_partial(S.search, needle), pieces)) == expected  #611 (line in Coconut source)
        for needle, hay, expected in cases  #612 (line in Coconut source)
        for pieces in splits(hay)))  #613 (line in Coconut source)
    assert through(_coconut_partial(S.search, b"ab"), []) == []  #615 (line in Coconut source)
    assert raised(lambda: S.search(b"", unIO(S.nullInput()))) is not None  #616 (line in Coconut source)



def test_text():  #619 (line in Coconut source)
    s = "aé€😀z"  #620 (line in Coconut source)
    assert all(  #621 (line in Coconut source)
        ("".join(through(S.decodeUtf8, pieces)) == s for pieces in splits(s.encode())))  #622 (line in Coconut source)
    assert raised(lambda: through(S.decodeUtf8, [b"a\xe2\x82",])) is not None  #624 (line in Coconut source)
    assert raised(lambda: through(S.decodeUtf8, [b"\xff",])) is not None  #625 (line in Coconut source)
    assert (  #626 (line in Coconut source)
        "".join(through(_coconut_partial(S.decodeUtf8With, lenientDecode), [b"a\xff", b"b", b"\xc3"]))  #627 (line in Coconut source)
        == "a\ufffdb\ufffd")  #628 (line in Coconut source)
    assert into(S.encodeUtf8, ["é",]) == ["é".encode(),]  #630 (line in Coconut source)



def test_builders():  #633 (line in Coconut source)
    small = [byteString(b"a"), (appended)(byteString(b"b"), byteString(b"c"))]  #634 (line in Coconut source)
    assert into(S.builderStream, small) == [b"abc",]  #635 (line in Coconut source)
    assert into(_coconut_partial(S.builderStreamWithBufferSize, 2), small * 2) == [b"ab", b"ca", b"bc"]  #636 (line in Coconut source)
    assert into(S.builderStream, [byteString(b"a"), flush, byteString(b"b")]) == [  #637 (line in Coconut source)
        b"a",  #638 (line in Coconut source)
        b"",  #639 (line in Coconut source)
        b"b"]  #640 (line in Coconut source)



@_coconut_tco  #644 (line in Coconut source)
def appended(a: T.Any, b: T.Any) -> T.Any:  #644 (line in Coconut source)
    return _coconut_tail_call_of(a.__mappend__)(b)  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appended)  #644 (line in Coconut source)


def test_debugging():  #647 (line in Coconut source)
    @do  #648 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #649 (line in Coconut source)
    async def program() -> IO[T.Any]:  #649 (line in Coconut source)
        notes, written = await listOutputStream()  #650 (line in Coconut source)
        source = await debugInput(  #651 (line in Coconut source)
            (lambda n: str(n).encode()), b"in", notes, await fromList([1,]))  #652 (line in Coconut source)
        await read(source)  #654 (line in Coconut source)
        await unRead(2, source)  #655 (line in Coconut source)
        await toList(source)  #656 (line in Coconut source)
        sink = await debugOutput(  #657 (line in Coconut source)
            (lambda n: str(n).encode()), b"out", notes, await S.nullOutput())  #658 (line in Coconut source)
        await write(Just(3), sink)  #660 (line in Coconut source)
        await write(nothing, sink)  #661 (line in Coconut source)
        long = await debugInputBS(b"long", notes, await fromList([b"abcdefghij" * 5,]))  #662 (line in Coconut source)
        await read(long)  #663 (line in Coconut source)
        short = await debugOutputBS(b"short", notes, await S.nullOutput())  #664 (line in Coconut source)
        await write(Just(b"ab"), short)  #665 (line in Coconut source)
        return pure(b"".join(await written))  #666 (line in Coconut source)


    assert unIO(program()) == (  #668 (line in Coconut source)
        b"in: got chunk: 1\nin: pushback: 2\nin: got chunk: 2\nin: got EOF\n" +  #669 (line in Coconut source)
        b"out: got chunk: 3\nout: got EOF\n" +  #670 (line in Coconut source)
        b'long: got chunk: "abcdefghijabcd ... ghijabcdefghij" (50 bytes)\n' +  #671 (line in Coconut source)
        b'short: got chunk: "ab"\n')  #672 (line in Coconut source)



def test_files(tmp_path):  #676 (line in Coconut source)
    path = str(tmp_path / "file")  #677 (line in Coconut source)
    unIO(S.withFileAsOutput(path, _coconut_partial(writeList, [b"one\n", b"two\n"])))  #678 (line in Coconut source)
    unIO(  #679 (line in Coconut source)
        S.withFileAsOutputExt(path, AppendMode(), NoBuffering(), _coconut_partial(writeList, [b"three",])))  #680 (line in Coconut source)
    assert unIO(S.withFileAsInput(path, lambda file: S.lines(file).__bind__(toList))) == [  #682 (line in Coconut source)
        b"one",  #683 (line in Coconut source)
        b"two",  #684 (line in Coconut source)
        b"three"]  #685 (line in Coconut source)
    assert unIO(S.withFileAsInputStartingAt(4, path, toList)) == [b"two\nthree",]  #687 (line in Coconut source)



def test_handles():  #690 (line in Coconut source)
    source = unIO(  #691 (line in Coconut source)
        fromList([b"", b"one\ntw", b"", b"o\n", b"x" * 100000]).__bind__(  #692 (line in Coconut source)
            S.inputStreamToHandle))  #693 (line in Coconut source)
    assert source.readline() == b"one\n"  #696 (line in Coconut source)
    assert source.readline() == b"two\n"  #697 (line in Coconut source)
    assert source.read() == b"x" * 100000  #698 (line in Coconut source)

    @do  #700 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #701 (line in Coconut source)
    async def writing() -> IO[T.Any]:  #701 (line in Coconut source)
        sink, written = await listOutputStream()  #702 (line in Coconut source)
        handle = await S.outputStreamToHandle(sink)  #703 (line in Coconut source)
        await hPut(handle, b"ab")  #704 (line in Coconut source)
        first = await written  #705 (line in Coconut source)
        await hPut(handle, b"cd")  #706 (line in Coconut source)
        await hClose(handle)  #707 (line in Coconut source)
        return pure((first, b"".join(await written)))  #708 (line in Coconut source)


    assert unIO(writing()) == ([b"ab",], b"cd")  #710 (line in Coconut source)

    @do  #712 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #713 (line in Coconut source)
    async def pair() -> IO[T.Any]:  #713 (line in Coconut source)
        sink, written = await listOutputStream()  #714 (line in Coconut source)
        handle = await S.streamPairToHandle(await fromList([b"question\n",]), sink)  #715 (line in Coconut source)
        question = await hGetLine(handle)  #716 (line in Coconut source)
        await hPut(handle, b"answer")  #717 (line in Coconut source)
        await hClose(handle)  #718 (line in Coconut source)
        return pure((question, b"".join(await written)))  #719 (line in Coconut source)


    assert unIO(pair())[1] == b"answer"  #721 (line in Coconut source)
    buffer = io.BytesIO()  #722 (line in Coconut source)
    into_buffer = unIO(S.handleToOutputStream(buffer))  #723 (line in Coconut source)
    unIO(writeList([b"ab", b"", b"c"], into_buffer))  #724 (line in Coconut source)
    assert buffer.getvalue() == b"abc"  #725 (line in Coconut source)
    both_ways = unIO(S.handleToStreams(io.BytesIO(b"ab")))  #726 (line in Coconut source)
    assert unIO(toList(both_ways[0])) == [b"ab",]  #727 (line in Coconut source)



def test_standard_streams(monkeypatch):  #730 (line in Coconut source)
    out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")  #731 (line in Coconut source)
    monkeypatch.setattr(sys, "stdout", out)  #732 (line in Coconut source)
    monkeypatch.setattr(  #733 (line in Coconut source)
        sys, "stdin", io.TextIOWrapper(io.BytesIO(b"ab\n"), encoding="utf-8"))  #734 (line in Coconut source)
    unIO(S.supply(S.stdin, S.stdout).__bind__(lambda _: write(Just(b""), S.stdout)))  #736 (line in Coconut source)
    assert out.buffer.getvalue() == b"ab\n"  #737 (line in Coconut source)



def test_processes():  #740 (line in Coconut source)
    code = "import sys; s = sys.stdin.read(); sys.stdout.write(s.upper()); sys.stderr.write('done')"  #741 (line in Coconut source)

    @do  #743 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #744 (line in Coconut source)
    async def program() -> IO[T.Any]:  #744 (line in Coconut source)
        stdin, stdout, stderr, process = await S.runInteractiveProcess(  #745 (line in Coconut source)
            sys.executable, ["-c", code], nothing, nothing)  #746 (line in Coconut source)
        await writeList([b"hel", b"lo"], stdin)  #748 (line in Coconut source)
        await write(nothing, stdin)  #749 (line in Coconut source)
        out = await toList(stdout)  #750 (line in Coconut source)
        err = await toList(stderr)  #751 (line in Coconut source)
        await waitForProcess(process)  #752 (line in Coconut source)
        return pure((b"".join(out), b"".join(err)))  #753 (line in Coconut source)


    assert unIO(program()) == (b"HELLO", b"done")  #755 (line in Coconut source)
    _, out, _, process = unIO(S.runInteractiveCommand("echo hello"))  #756 (line in Coconut source)
    assert b"".join(unIO(toList(out))).strip() == b"hello"  #757 (line in Coconut source)
    unIO(waitForProcess(process))  #758 (line in Coconut source)



def test_sockets():  #761 (line in Coconut source)
    @do  #762 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #763 (line in Coconut source)
    async def program() -> IO[T.Any]:  #763 (line in Coconut source)
        ours, theirs = map(Socket, socket.socketpair())  #764 (line in Coconut source)
        to_us, to_them = await S.socketToStreams(ours)  #765 (line in Coconut source)
        their_input, their_output = await S.socketToStreamsWithBufferSize(3, theirs)  #766 (line in Coconut source)
        await writeList([b"hel", b"", b"lo"], to_them)  #767 (line in Coconut source)
        await write(nothing, to_them)  #768 (line in Coconut source)
        heard = await S.readExactly(5, their_input)  #769 (line in Coconut source)
        await write(Just(b"hi"), their_output)  #770 (line in Coconut source)
        answer = await S.readExactly(2, to_us)  #771 (line in Coconut source)
        await close(ours)  #772 (line in Coconut source)
        end = await read(their_input)  #773 (line in Coconut source)
        await close(theirs)  #774 (line in Coconut source)
        return pure((heard, answer, end))  #775 (line in Coconut source)


    assert unIO(program()) == (b"hello", b"hi", nothing)  #777 (line in Coconut source)



def test_channels():  #780 (line in Coconut source)
    @do  #781 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #782 (line in Coconut source)
    async def piped() -> IO[T.Any]:  #782 (line in Coconut source)
        source, sink = await makeChanPipe()  #783 (line in Coconut source)
        await forkIO(writeList(range(10), sink).__bind__(lambda _: write(nothing, sink)))  #784 (line in Coconut source)
        return pure(await toList(source))  #785 (line in Coconut source)


    assert unIO(piped()) == list(range(10))  #787 (line in Coconut source)

    @do  #789 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #790 (line in Coconut source)
    async def through_chan() -> IO[T.Any]:  #790 (line in Coconut source)
        chan = await newChan  #791 (line in Coconut source)
        await inputToChan(await fromList([1, 2]), chan)  #792 (line in Coconut source)
        return pure(await toList(await chanToInput(chan)))  #793 (line in Coconut source)


    assert unIO(through_chan()) == [1, 2]  #795 (line in Coconut source)



def test_merging():  #798 (line in Coconut source)
    merged = unIO(concurrentMerge([unIO(fromList(range(i, 30, 3))) for i in range(3)]))  #799 (line in Coconut source)
    assert sorted(unIO(toList(merged))) == list(range(30))  #800 (line in Coconut source)
    assert unIO(concurrentMerge([]).__bind__(toList)) == []  #801 (line in Coconut source)
    bad = unIO(S.makeInputStream(IO(lambda: Just(int("bad")))))  #802 (line in Coconut source)
    good = unIO(fromList([1, 2, 3]))  #803 (line in Coconut source)
    failing = unIO(concurrentMerge([bad, good]))  #804 (line in Coconut source)
    attempts = [safe_call(unIO, read(failing)) for _ in range(6)]  #805 (line in Coconut source)
    assert len([x for x in attempts if (_coconut.isinstance)(x.error, ValueError)]) == 1  #806 (line in Coconut source)
    assert [x.result for x in attempts if (isinstance)(x.result, Just)] == [  #807 (line in Coconut source)
        Just(1),  #808 (line in Coconut source)
        Just(2),  #809 (line in Coconut source)
        Just(3)]  #810 (line in Coconut source)



def test_parsing():  #814 (line in Coconut source)
    source = unIO(fromList(["12", "", "3 4", " x"]))  #815 (line in Coconut source)
    spaced = skipSpace.__bind__(lambda _: decimal).__bind__(lambda n: skipSpace.__fmap__(const(n)))  #816 (line in Coconut source)
    assert unIO(PT.parseFromStream(spaced, source)) == 123  #817 (line in Coconut source)
    assert unIO(PT.parseFromStream(spaced, source)) == 4  #818 (line in Coconut source)
    err = raised(lambda: unIO(PT.parseFromStream((_coconut_op_U3c_U3f_U3e)(spaced, "number"), source)))  #819 (line in Coconut source)
    assert (isinstance)(err, ParseException) and "[parsing number" in str(err)  #820 (line in Coconut source)
    assert unIO(toList(source)) == ["x",]  #821 (line in Coconut source)
    whole = unIO(fromList([b"ab",]))  #822 (line in Coconut source)
    assert unIO(PB.parseFromStream(AB.takeByteString, whole)) == b"ab"  #823 (line in Coconut source)
    assert unIO(PB.parseFromStream(AB.takeByteString, whole)) == b""  #824 (line in Coconut source)



def test_parsing_values():  #827 (line in Coconut source)
    parser = endOfInput.__fmap__(const(nothing)).__alt__(  #828 (line in Coconut source)
        decimal.__bind__(lambda n: skipSpace.__fmap__(const(Just(n)))))  #829 (line in Coconut source)
    assert through(_coconut_partial(PT.parserToInputStream, parser), ["1 2", "2 ", "3"]) == [1, 22, 3]  #831 (line in Coconut source)



def test_decompressing():  #834 (line in Coconut source)
    data = os.urandom(50000) + bytes(200000)  #835 (line in Coconut source)
    gz, zl = _gzip.compress(data), _zlib.compress(data)  #836 (line in Coconut source)
    in_pieces = lambda bs, n: [bs[i:i + n] for i in range(0, len(bs), n)]  #837 (line in Coconut source)
    assert all(  #838 (line in Coconut source)
        (b"".join(through(func, in_pieces(bs, n))) == data  #839 (line in Coconut source)
        for func, bs in [(S.gunzip, gz), (S.decompress, zl)]  #840 (line in Coconut source)
        for n in [997, 40000, 10**6]))  #841 (line in Coconut source)
    assert max(_coconut.map(len, through(S.gunzip, [gz,]))) <= 32752  #843 (line in Coconut source)
    small = _gzip.compress(b"ab")  #844 (line in Coconut source)
    assert all(  #845 (line in Coconut source)
        (b"".join(through(S.gunzip, pieces)) == b"abab" for pieces in splits(small * 2)))  #846 (line in Coconut source)
    assert through(S.gunzip, []) == []  #848 (line in Coconut source)
    assert (  #849 (line in Coconut source)
        [type(raised(lambda: through(S.gunzip, [bs,]))) for bs in [small[:-3], small[:5]]]  #850 (line in Coconut source)
        == [TruncatedInput,] * 2)  #851 (line in Coconut source)
    assert (  #853 (line in Coconut source)
        (isinstance)(raised(lambda: through(S.gunzip, [b"not compressed",])), DecompressError))  #854 (line in Coconut source)

    def left(func: T.Any, pieces: _coconut.typing.Sequence[bytes]) -> bytes:  #857 (line in Coconut source)
        source = unIO(fromList(pieces))  #858 (line in Coconut source)
        assert b"".join(unIO(func(source).__bind__(toList))) == b"ab"  #859 (line in Coconut source)
        return b"".join(unIO(toList(source)))  #860 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(left, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #857 (line in Coconut source)


    assert all(  #862 (line in Coconut source)
        (left(S.gunzip, pieces) == b"\x1frest" for pieces in splits(small + b"\x1frest")))  #863 (line in Coconut source)
    assert all(  #865 (line in Coconut source)
        (left(S.decompress, pieces) == b"rest"  #866 (line in Coconut source)
        for pieces in splits(_zlib.compress(b"ab") + b"rest")))  #867 (line in Coconut source)



def test_compressing():  #871 (line in Coconut source)
    level = S.defaultCompressionLevel  #872 (line in Coconut source)
    pieces = [b"hello ", b"", b"world"]  #873 (line in Coconut source)
    assert _gzip.decompress(b"".join(into(_coconut_partial(S.gzip, level), pieces))) == b"hello world"  #874 (line in Coconut source)
    assert (  #875 (line in Coconut source)
        _zlib.decompress(b"".join(into(_coconut_partial(S.compress, S.CompressionLevel(20)), pieces)))  #876 (line in Coconut source)
        == b"hello world")  #877 (line in Coconut source)
    flushed = into(_coconut_partial(S.gzip, level), pieces)  #879 (line in Coconut source)
    so_far = b"".join(flushed[:flushed.index(b"")])  #880 (line in Coconut source)
    assert _zlib.decompressobj(31).decompress(so_far) == b"hello "  #881 (line in Coconut source)
    builders = [byteString(b"hello "), flush, byteString(b"world")]  #882 (line in Coconut source)
    built = [  #883 (line in Coconut source)
        b"".join((b.build() for b in into(_coconut_partial(func, level), builders)))  #884 (line in Coconut source)
        for func in [S.gzipBuilder, S.compressBuilder]]  #885 (line in Coconut source)
    assert (  #887 (line in Coconut source)
        [_gzip.decompress(built[0]), _zlib.decompress(built[1])] == [b"hello world",] * 2)  #888 (line in Coconut source)
