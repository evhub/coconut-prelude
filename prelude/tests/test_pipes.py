#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x78680cd8

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/tests/test_pipes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Pipes and Pipes.Prelude."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

import prelude.Pipes.Prelude as P  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import seqM  #7 (line in Coconut source)
from prelude.base.classes import mempty  #7 (line in Coconut source)
from prelude.base.classes import empty  #7 (line in Coconut source)
from prelude.base.classes import alt  #7 (line in Coconut source)
from prelude.base.classes import guard  #7 (line in Coconut source)
from prelude.base.classes import liftIO  #7 (line in Coconut source)
from prelude.base.classes import lift  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.io import putStrLn  #9 (line in Coconut source)
from prelude.Data.IORef import newIORef  #10 (line in Coconut source)
from prelude.Data.IORef import readIORef  #10 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #10 (line in Coconut source)
from prelude.Control.Monad.State.Class import get  #11 (line in Coconut source)
from prelude.Control.Monad.State.Class import put  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #12 (line in Coconut source)
from prelude.Control.Monad.State import modify  #13 (line in Coconut source)
from prelude.Control.Monad.State import execState  #13 (line in Coconut source)
from prelude.System.IO import withFile  #14 (line in Coconut source)
from prelude.System.IO import ReadMode  #14 (line in Coconut source)
from prelude.Pipes import Producer  #15 (line in Coconut source)
from prelude.Pipes import Pipe  #15 (line in Coconut source)
from prelude.Pipes import Finished  #15 (line in Coconut source)
from prelude.Pipes import Awaited  #15 (line in Coconut source)
from prelude.Pipes import Yielded  #15 (line in Coconut source)
from prelude.Pipes import runEffect  #15 (line in Coconut source)
from prelude.Pipes import step  #15 (line in Coconut source)
from prelude.Pipes import next  #15 (line in Coconut source)
from prelude.Pipes import request  #15 (line in Coconut source)
from prelude.Pipes import respond  #15 (line in Coconut source)
from prelude.Pipes import yield_  #15 (line in Coconut source)
from prelude.Pipes import await_  #15 (line in Coconut source)
from prelude.Pipes import each  #15 (line in Coconut source)
from prelude.Pipes import cat  #15 (line in Coconut source)
from prelude.Pipes import for_  #15 (line in Coconut source)
from prelude.Pipes import ListT  #15 (line in Coconut source)
from prelude.Pipes import every  #15 (line in Coconut source)
from prelude.Pipes import runListT  #15 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U2d_U3e  #35 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3c_U2d_U3c  #35 (line in Coconut source)
from prelude.Pipes import _coconut_op_U7e_U3e  #35 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U7e  #35 (line in Coconut source)
from prelude.Pipes import _coconut_op_U2b_U3e_U3e  #35 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U3e_U7e  #35 (line in Coconut source)
from prelude.tests.helpers import raised  #43 (line in Coconut source)


def items(p: Producer[T.Any, T.Any]) -> list:  #46 (line in Coconut source)
    return (list)(P.toList(p))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(items)  #46 (line in Coconut source)


@do  #49 (line in Coconut source)
async def pairs() -> Pipe[int, (_coconut.typing.Tuple[int, int]), T.Never]:  #50 (line in Coconut source)
    x = await await_  #51 (line in Coconut source)
    y = await await_  #52 (line in Coconut source)
    await yield_((x, y))  #53 (line in Coconut source)
    return pairs()  #54 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs)  #49 (line in Coconut source)


def test_connect() -> None:  #57 (line in Coconut source)
    assert items((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(each(count()), pairs()), P.take(2))) == [(0, 1), (2, 3)]  #58 (line in Coconut source)
    assert items(each([1, 2, 3])) == [1, 2, 3]  #59 (line in Coconut source)
    assert items((_coconut_op_U3e_U2d_U3e)(each([1, 2, 3]), cat)) == [1, 2, 3] == items((_coconut_op_U3c_U2d_U3c)(cat, each([1, 2, 3])))  #60 (line in Coconut source)
# associativity
    f, g, h = P.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), pairs(), P.drop(1)  #62 (line in Coconut source)
    assert items((_coconut_op_U3e_U2d_U3e)(((_coconut_op_U3e_U2d_U3e)(((_coconut_op_U3e_U2d_U3e)(each(range(6)), f)), g)), h)) == [(3, 4), (5, 6)]  #63 (line in Coconut source)
    assert items((_coconut_op_U3e_U2d_U3e)(each(range(6)), ((_coconut_op_U3e_U2d_U3e)(f, ((_coconut_op_U3e_U2d_U3e)(g, h)))))) == [(3, 4), (5, 6)]  #64 (line in Coconut source)
# whichever stage finishes first gives the result
    assert unIO(runEffect((_coconut_op_U3e_U2d_U3e)((bind)(each([1, 2]), (lambda _: pure("up"))), P.drain))) == "up"  #66 (line in Coconut source)
    assert unIO(runEffect((_coconut_op_U3e_U2d_U3e)(each(count()), ((bind)(await_, (lambda x: pure(x + 1))))))) == 1  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_connect)  #57 (line in Coconut source)


def test_each() -> None:  #70 (line in Coconut source)
    assert items(each({"a": 1, "b": 2})) == [1, 2]  # a Data.Map  #71 (line in Coconut source)
    assert items(each(Just(3))) == [3,]  #72 (line in Coconut source)
    assert items(each(nothing)) == []  #73 (line in Coconut source)
# an iterator is only consumed once, but its producer can run again
    p = each(iter([1, 2, 3]))  #75 (line in Coconut source)
    assert items(p) == items(p) == [1, 2, 3]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_each)  #70 (line in Coconut source)


def test_effects_are_interleaved() -> None:  #79 (line in Coconut source)
    log = unIO(newIORef([]))  #80 (line in Coconut source)
    note = lambda s, x: modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [(s, x),]}, 2, ())))  #81 (line in Coconut source)
    source = (_coconut_op_U3e_U2d_U3e)(each([1, 2, 3]), P.chain(_coconut_partial(note, "made")))  #82 (line in Coconut source)
    unIO(runEffect((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(source, P.take(2)), P.mapM_(_coconut_partial(note, "used")))))  #83 (line in Coconut source)
    assert unIO(readIORef(log)) == [("made", 1), ("used", 1), ("made", 2), ("used", 2)]  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_effects_are_interleaved)  #79 (line in Coconut source)


def test_io(tmp_path: T.Any, capsys: T.Any) -> None:  #87 (line in Coconut source)
    path = tmp_path / "in.txt"  #88 (line in Coconut source)
    path.write_text("1\nx\n3")  #89 (line in Coconut source)
    prog = withFile(str(path), ReadMode(), lambda h: runEffect((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(P.fromHandle(h), P.read), P.map((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))), P.print)))  #90 (line in Coconut source)
    unIO(prog)  #91 (line in Coconut source)
    assert capsys.readouterr().out == "2\n6\n"  #92 (line in Coconut source)
    unIO(runEffect((_coconut_op_U3e_U2d_U3e)(each(["a", "b"]), P.stdoutLn)))  #93 (line in Coconut source)
    assert capsys.readouterr().out == "a\nb\n"  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_io)  #87 (line in Coconut source)


def test_for_and_feed() -> None:  #97 (line in Coconut source)
    twice = lambda x: (seqM)(yield_(x), yield_(x))  #98 (line in Coconut source)
    assert items(for_(each([1, 2]), twice)) == [1, 1, 2, 2]  #99 (line in Coconut source)
    assert items(((_coconut_op_U7e_U3e)(each, twice))([1, 2])) == [1, 1, 2, 2]  #100 (line in Coconut source)
# nested bodies keep their place
    assert items(for_(each([1, 2]), lambda x: for_(each("ab"), lambda y: yield_((x, y))))) == [(1, "a"), (1, "b"), (2, "a"), (2, "b")]  #102 (line in Coconut source)
# each await_ runs the action on the left
    log = unIO(newIORef(0))  #106 (line in Coconut source)
    tick = (seqM)(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), readIORef(log))  #107 (line in Coconut source)
    assert unIO(runEffect((_coconut_op_U3e_U7e)(lift(tick), ((bind)(await_, (lambda x: (bind)(await_, (lambda y: pure((x, y)))))))))) == (1, 2)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_for_and_feed)  #97 (line in Coconut source)


def test_bidirectional() -> None:  #111 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def server(n: int) -> T.Any:  #112 (line in Coconut source)
        return _coconut_tail_call_of((bind))(respond(n * 2), server)  #112 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, {"int": lambda: int, "T": lambda: T})  #112 (line in Coconut source)


    client = (bind)(request(1), (lambda a: (bind)(request(a + 1), (lambda b: pure((a, b))))))  #114 (line in Coconut source)
    assert unIO(runEffect((_coconut_op_U2b_U3e_U3e)(server, client))) == (2, 6)  #115 (line in Coconut source)

    @_coconut_tco  #117 (line in Coconut source)
    def receiver(n: int) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of((bind))(request(n + 1), receiver)  #117 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiver, None, {"int": lambda: int, "T": lambda: T})  #117 (line in Coconut source)


    pusher = (bind)(respond(1), (lambda a: (bind)(respond(a * 10), (lambda b: pure((a, b))))))  #119 (line in Coconut source)
    assert unIO(runEffect((_coconut_op_U3e_U3e_U7e)(pusher, receiver))) == (2, 21)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bidirectional)  #111 (line in Coconut source)


def test_step_and_next() -> None:  #123 (line in Coconut source)
    _coconut_match_to_0 = unIO(next(each([1, 2])))  #124 (line in Coconut source)
    _coconut_match_check_0 = False  #124 (line in Coconut source)
    if TYPE_CHECKING:  #124 (line in Coconut source)
        _coconut_match_temp_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        x = _coconut_sentinel  #124 (line in Coconut source)
        rest = _coconut_sentinel  #124 (line in Coconut source)
    _coconut_match_temp_1 = Right  #124 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_1)):  #124 (line in Coconut source)
        _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #124 (line in Coconut source)
        _coconut_match_check_0 = True  #124 (line in Coconut source)
    _coconut_match_temp_3 = False  #124 (line in Coconut source)
    _coconut_match_temp_4 = False  #124 (line in Coconut source)
    if _coconut_match_check_0:  #124 (line in Coconut source)
        _coconut_match_check_0 = False  #124 (line in Coconut source)
        if not _coconut_match_check_0 and not TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_match_temp_5 = False  #124 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #124 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_temp_2:  #124 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_to_0  #124 (line in Coconut source)
                if TYPE_CHECKING:  #124 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_tuple_getitem(_coconut_match_temp_6, _coconut_all_fields)  #124 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_7) >= 1:  #124 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7[0]  #124 (line in Coconut source)
                    _coconut_match_temp_9 = (_coconut.len(_coconut_match_temp_7) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_7) <= _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_6, "_coconut_data_defaults", {}) and _coconut_match_temp_7[i] == _coconut.getattr(_coconut_match_temp_6, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_6, "__match_args__") else _coconut.len(_coconut_match_temp_7) == 1  #124 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2) and (_coconut_match_temp_9):  #124 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_8[1]  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #124 (line in Coconut source)
                    x = _coconut_match_set_name_x  #124 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #124 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #124 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_5):  #124 (line in Coconut source)
                _coconut_match_temp_3 = True  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if not _coconut_match_temp_2:  #124 (line in Coconut source)
                if TYPE_CHECKING:  #124 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_match_to_0, Right)  #124 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_self_match(Right, _coconut_match_to_0)  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_self_match(Right, _coconut_match_to_0)  #124 (line in Coconut source)
                _coconut_match_check_0 = True  #124 (line in Coconut source)
            _coconut_match_temp_10 = False  #124 (line in Coconut source)
            _coconut_match_temp_11 = False  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                _coconut_match_check_0 = False  #124 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #124 (line in Coconut source)
                    _coconut_match_temp_12 = False  #124 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #124 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #124 (line in Coconut source)
                    if (_coconut_match_temp_0) and ((_coconut.isinstance(_coconut_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 2):  #124 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_to_0[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_to_0[1]  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
                    if _coconut_match_check_0:  #124 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #124 (line in Coconut source)
                            x = _coconut_match_set_name_x  #124 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #124 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #124 (line in Coconut source)
                    if _coconut_match_check_0 and (_coconut_match_temp_12):  #124 (line in Coconut source)
                        _coconut_match_temp_10 = True  #124 (line in Coconut source)

                if not _coconut_match_check_0:  #124 (line in Coconut source)
                    _coconut_match_temp_13 = False  #124 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #124 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #124 (line in Coconut source)
                    if not _coconut_match_temp_0:  #124 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #124 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_14) is not _coconut.tuple:  #124 (line in Coconut source)
                            raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #124 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_14) < 1:  #124 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_14),))  #124 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_14[0], _coconut_sentinel)  #124 (line in Coconut source)
                        if (_coconut_match_temp_15 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_15, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #124 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)  #124 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_15[0]  #124 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_15[1]  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
                    if _coconut_match_check_0:  #124 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #124 (line in Coconut source)
                            x = _coconut_match_set_name_x  #124 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #124 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #124 (line in Coconut source)
                    if _coconut_match_check_0 and (_coconut_match_temp_13):  #124 (line in Coconut source)
                        _coconut_match_temp_11 = True  #124 (line in Coconut source)


            if _coconut_match_check_0 and (_coconut_match_temp_10 or _coconut_match_temp_11):  #124 (line in Coconut source)
                _coconut_match_temp_4 = True  #124 (line in Coconut source)


    if _coconut_match_check_0 and (_coconut_match_temp_3 or _coconut_match_temp_4):  #124 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Right((x, rest)) in unIO(next(each([1, 2]))):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)
    if _coconut_match_check_0:  #124 (line in Coconut source)
        assert x == 1, _coconut_assert_msg('x == 1', 'x', x)  #125 (line in Coconut source)
        assert items(rest) == [2,]  #126 (line in Coconut source)
    else:  #127 (line in Coconut source)
        assert False  #128 (line in Coconut source)
    assert unIO(next(pure("done"))) == Left("done")  #129 (line in Coconut source)
    assert unIO(runEffect(step(pure(1)))) == Finished(1)  #130 (line in Coconut source)
    awaited = unIO(runEffect(step((bind)(await_, yield_))))  #131 (line in Coconut source)
    assert (isinstance)(awaited, Awaited)  #132 (line in Coconut source)
    yielded = unIO(runEffect(step(awaited.resume(5))))  #133 (line in Coconut source)
    assert (isinstance)(yielded, Yielded) and yielded.x == 5  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_step_and_next)  #123 (line in Coconut source)


def test_errors() -> None:  #137 (line in Coconut source)
    assert "still awaits" in str(raised(lambda: runEffect(cat)))  #138 (line in Coconut source)
    unconnected: T.Any = each([1,])  # (without the T.Any, a type error)  #139 (line in Coconut source)
    assert "still yields" in str(raised(lambda: runEffect(unconnected)))  #140 (line in Coconut source)
    assert "not a proxy" in str(raised(lambda: runEffect((_coconut_op_U3e_U2d_U3e)((bind)(yield_(1), (lambda _: 3)), P.drain))))  #141 (line in Coconut source)
    assert "toListM" in str(raised(lambda: items(P.replicateM(1, IO(lambda: 1)))))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #137 (line in Coconut source)


def test_pipes_prelude() -> None:  #145 (line in Coconut source)
    run = lambda p, xs: items((_coconut_op_U3e_U2d_U3e)(each(xs), p))  #146 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _coconut_lambda_0(x: int):  #147 (line in Coconut source)
        if x > 2:  #147 (line in Coconut source)
            return _coconut_tail_call_of(Just)(-x)  #147 (line in Coconut source)
        return nothing  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"int": lambda: int})  #147 (line in Coconut source)



    cases = [(P.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [2, 3, 4, 5]), (P.filter((_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ()))), [1, 3]), (P.mapMaybe(_coconut_lambda_0), [-3, -4]), (P.mapFoldable(range), [0, 0, 1, 0, 1, 2, 0, 1, 2, 3]), (P.take(0), []), (P.take(9), [1, 2, 3, 4]), (P.drop(3), [4,]), (P.takeWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ()))), [1, 2]), (P.dropWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ()))), [3, 4]), (P.scan((_coconut.operator.add), 0, ident), [0, 1, 3, 6, 10]), (P.scanM(lambda x, y: pure(x * y), pure(1), pure), [1, 1, 2, 6, 24]), (P.findIndices((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ()))), [2, 3]), (P.elemIndices(2), [1,]), (P.show, ["1", "2", "3", "4"]), (P.mapM(lambda x: pure(x * 2)), [2, 4, 6, 8]), (P.filterM(lambda x: pure(x > 3)), [4,]), (P.wither(lambda x: pure(Just(x) if x == 1 else nothing)), [1,]), (P.tee((_coconut_op_U3e_U2d_U3e)(P.take(2), P.drain)), [1, 2]), (P.tee(P.drain), [1, 2, 3, 4])]  #147 (line in Coconut source)
    assert [run(p, [1, 2, 3, 4]) for p, _ in cases] == [expected for _, expected in cases]  #168 (line in Coconut source)
    assert run(P.concat, [[1,], [], [2, 3]]) == [1, 2, 3]  #169 (line in Coconut source)
    assert run(P.read, ["1", "x", "[2]"]) == [1, [2,]]  #170 (line in Coconut source)
    assert run(P.sequence, [pure(1), pure(2)]) == [1, 2]  #171 (line in Coconut source)
    countdown = lambda n: pure(Left("liftoff") if n == 0 else Right((n, n - 1)))  #172 (line in Coconut source)
    assert unIO(P.toListM_(P.unfoldr(countdown, 3))) == ([3, 2, 1], "liftoff")  #173 (line in Coconut source)
    assert items(P.zip(each(count()), each("ab"))) == [(0, "a"), (1, "b")]  #174 (line in Coconut source)
    assert items(P.zipWith((_coconut.operator.add), each([1, 2]), each(count(10)))) == [11, 13]  #175 (line in Coconut source)
    assert unIO(runEffect((_coconut_op_U3e_U2d_U3e)(each(count()), ((_coconut_op_U3e_U2d_U3e)(P.takeWhile_((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ()))), P.drain))))) == 3  #176 (line in Coconut source)
    assert ((list)(_coconut_iter_getitem(P.toList((_coconut_op_U3e_U2d_U3e)(each(count()), P.map((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))), _coconut.slice(None, 3)))) == [0, 2, 4]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pipes_prelude)  #145 (line in Coconut source)


def test_folds() -> None:  #180 (line in Coconut source)
    xs = each([3, 1, 2])  #181 (line in Coconut source)
    none = each([])  #182 (line in Coconut source)
    nats = each(count())  #183 (line in Coconut source)
    cases = [(P.sum(xs), 6), (P.product(xs), 6), (P.length(xs), 3), (P.toListM(xs), [3, 1, 2]), (P.toListM(none), []), (P.maximum(xs), Just(3)), (P.minimum(xs), Just(1)), (P.minimum(none), nothing), (P.head(nats), Just(0)), (P.head(none), nothing), (P.last(xs), Just(2)), (P.index(5, nats), Just(5)), (P.find((_coconut_complex_partial(_coconut.operator.gt, {1: 6}, 2, ())), nats), Just(7)), (P.findIndex((_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ())), xs), Just(1)), (P.null(none), True), (P.null(nats), False), (P.any((_coconut_complex_partial(_coconut.operator.gt, {1: 6}, 2, ())), nats), True), (P.all((_coconut_complex_partial(_coconut.operator.lt, {1: 6}, 2, ())), nats), False), (P.all((_coconut_complex_partial(_coconut.operator.lt, {1: 6}, 2, ())), xs), True), (P.and_(each([True, False])), False), (P.or_(each([True, False])), True), (P.elem(9, nats), True), (P.notElem(9, xs), True), (P.fold(lambda acc, x: acc + str(x), "", len, xs), 3), (P.fold_((_coconut.operator.add), 0, ident, (bind)(xs, (lambda _: pure("r")))), (6, "r")), (P.foldM(lambda acc, x: pure(acc * 10 + x), pure(0), pure, xs), 312)]  #184 (line in Coconut source)
    assert [unIO(m) for m, _ in cases] == [expected for _, expected in cases]  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #180 (line in Coconut source)


def test_foldM_effects(capsys: T.Any) -> None:  #215 (line in Coconut source)
    summed = P.foldM(lambda acc, x: (seqM)(putStrLn("{_coconut_format_0}+{_coconut_format_1}".format(_coconut_format_0=(acc), _coconut_format_1=(x))), pure(acc + x)), pure(0), pure, each([1, 2, 3]))  #216 (line in Coconut source)
    assert unIO(summed) == 6  #217 (line in Coconut source)
    assert capsys.readouterr().out == "0+1\n1+2\n3+3\n"  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_foldM_effects)  #215 (line in Coconut source)


@do  #221 (line in Coconut source)
async def numbered() -> Pipe[str, str, T.Never]:  #222 (line in Coconut source)
    line = await await_  #223 (line in Coconut source)
    n: int = await get  #224 (line in Coconut source)
    await put(n + 1)  #225 (line in Coconut source)
    await yield_("{_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(n), _coconut_format_1=(line)))  #226 (line in Coconut source)
    return numbered()  #227 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbered)  #221 (line in Coconut source)


def test_over_state() -> None:  #230 (line in Coconut source)
    assert runStateT(P.toListM((_coconut_op_U3e_U2d_U3e)(each("ab"), numbered())), 1).val == (["1: a", "2: b"], 3)  #231 (line in Coconut source)
# over IO as well
    prog = runEffect((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(each("ab"), numbered()), P.stdoutLn))  #233 (line in Coconut source)
    assert unIO(evalStateT(prog, 1)) == ()  #234 (line in Coconut source)
    assert execState(runEffect((_coconut_op_U3e_U2d_U3e)(each(range(5)), P.mapM_(lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))))), 0) == 10  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_over_state)  #230 (line in Coconut source)


def test_over_list() -> None:  #238 (line in Coconut source)
    """The inner monad can run the rest of the stream more than once."""  #239 (line in Coconut source)
    coin = lift([0, 1])  #240 (line in Coconut source)
    flips = (bind)((seqM)((seqM)((bind)(coin, yield_), each([7,])), coin), yield_)  #241 (line in Coconut source)
    assert P.toListM(for_(flips, yield_)) == [[0, 7, 0], [0, 7, 1], [1, 7, 0], [1, 7, 1]]  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_over_list)  #238 (line in Coconut source)


@do  #245 (line in Coconut source)
async def triples(n: int) -> ListT[(_coconut.typing.Tuple[int, int, int])]:  #246 (line in Coconut source)
    a = await ListT(each(range(1, n)))  #247 (line in Coconut source)
    b = await ListT(each(range(a, n)))  #248 (line in Coconut source)
    c = await ListT(each(range(b, n)))  #249 (line in Coconut source)
    await guard(a**2 + b**2 == c**2)  #250 (line in Coconut source)
    await liftIO(putStrLn("found {_coconut_format_0}".format(_coconut_format_0=(c))))  #251 (line in Coconut source)
    return ListT(yield_((a, b, c)))  #252 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(triples)  #245 (line in Coconut source)


def test_listT(capsys: T.Any) -> None:  #255 (line in Coconut source)
    assert unIO(P.toListM(every(triples(11)))) == [(3, 4, 5), (6, 8, 10)]  #256 (line in Coconut source)
    assert capsys.readouterr().out == "found 5\nfound 10\n"  #257 (line in Coconut source)
    assert unIO(P.head(every(triples(100)))) == Just((3, 4, 5))  #258 (line in Coconut source)
    assert capsys.readouterr().out == "found 5\n"  #259 (line in Coconut source)
    both = (alt)((alt)((alt)(ListT(each([1,])), empty), pure(2)), mempty)  #260 (line in Coconut source)
    assert items(every(both)) == [1, 2]  #261 (line in Coconut source)
    unIO(runListT((bind)(ListT(each([1, 2])), (lambda x: lift(putStrLn(str(x)))))))  #262 (line in Coconut source)
    assert capsys.readouterr().out == "1\n2\n"  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_listT)  #255 (line in Coconut source)


def test_stack_safety() -> None:  #266 (line in Coconut source)
    n = 20000  #267 (line in Coconut source)
    assert unIO(P.length((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(each(range(n)), P.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), P.filter((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())))))) == n  #268 (line in Coconut source)
    unIO(runEffect((_coconut_op_U3e_U2d_U3e)(each(range(n)), P.mapM_(lambda _: IO(lambda: ())))))  #269 (line in Coconut source)
# deeply nested on either side
    stages = 200  #271 (line in Coconut source)
    ident_pipe = P.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #272 (line in Coconut source)
    left = reduce(lambda acc, _: (_coconut_op_U3e_U2d_U3e)(acc, ident_pipe), range(stages), each([0, 0]))  #273 (line in Coconut source)
    assert items(left) == [stages,] * 2  #274 (line in Coconut source)
    right = reduce(lambda acc, _: (_coconut_op_U3e_U2d_U3e)(ident_pipe, acc), range(stages), ident_pipe)  #275 (line in Coconut source)
    assert items((_coconut_op_U3e_U2d_U3e)(each([0, 0]), right)) == [stages + 1,] * 2  #276 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stack_safety)  #266 (line in Coconut source)
