#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x80c0f82b

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_streaming.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Streaming, mostly from the streaming package's documentation and tests."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)


from prelude import IO  #6 (line in Coconut source)
from prelude import Just  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import compare  #6 (line in Coconut source)
from prelude import even  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import pure  #6 (line in Coconut source)
from prelude import show  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.State import get  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runState  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #11 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #12 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #13 (line in Coconut source)
from prelude.Data.IORef import newIORef  #13 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
from prelude.Data.Ord import comparing  #14 (line in Coconut source)
from prelude.Pipes import yield_ as pipes_yield  #15 (line in Coconut source)
from prelude.Streaming import Compose  #16 (line in Coconut source)
from prelude.Streaming import InL  #16 (line in Coconut source)
from prelude.Streaming import InR  #16 (line in Coconut source)
from prelude.Streaming import Of  #16 (line in Coconut source)
from prelude.Streaming import Stream  #16 (line in Coconut source)
from prelude.Streaming import chunksOf  #16 (line in Coconut source)
from prelude.Streaming import concats  #16 (line in Coconut source)
from prelude.Streaming import cutoff  #16 (line in Coconut source)
from prelude.Streaming import decompose  #16 (line in Coconut source)
from prelude.Streaming import destroy  #16 (line in Coconut source)
from prelude.Streaming import effect  #16 (line in Coconut source)
from prelude.Streaming import expand  #16 (line in Coconut source)
from prelude.Streaming import groups  #16 (line in Coconut source)
from prelude.Streaming import hoist  #16 (line in Coconut source)
from prelude.Streaming import interleaves  #16 (line in Coconut source)
from prelude.Streaming import intercalates  #16 (line in Coconut source)
from prelude.Streaming import iterT  #16 (line in Coconut source)
from prelude.Streaming import lift  #16 (line in Coconut source)
from prelude.Streaming import mapped  #16 (line in Coconut source)
from prelude.Streaming import maps  #16 (line in Coconut source)
from prelude.Streaming import mapsM_  #16 (line in Coconut source)
from prelude.Streaming import repeatsM  #16 (line in Coconut source)
from prelude.Streaming import replicates  #16 (line in Coconut source)
from prelude.Streaming import run  #16 (line in Coconut source)
from prelude.Streaming import separate  #16 (line in Coconut source)
from prelude.Streaming import takes  #16 (line in Coconut source)
from prelude.Streaming import unfold  #16 (line in Coconut source)
from prelude.Streaming import unseparate  #16 (line in Coconut source)
from prelude.Streaming import untilJust  #16 (line in Coconut source)
from prelude.Streaming import unzips  #16 (line in Coconut source)
from prelude.Streaming import wrap  #16 (line in Coconut source)
from prelude.Streaming import yields  #16 (line in Coconut source)
from prelude.Streaming import zips  #16 (line in Coconut source)
from prelude.Streaming import zipsWith  #16 (line in Coconut source)
import prelude.Pipes.Prelude as P  #52 (line in Coconut source)
import prelude.Streaming.Prelude as S  #53 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    Elems = _coconut.TypeAliasType("Elems", 'Stream[Of[T.Any, T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Elems = _coconut_type_alias('Elems', 'Stream[Of[T.Any, T.Any], T.Any]', _coconut.globals())  #56 (line in Coconut source)



@_coconut_tco  #59 (line in Coconut source)
def elems(stream: T.Any) -> T.Any:  #59 (line in Coconut source)
    return _coconut_tail_call_of(unIO)((_coconut_op_U3e_U3e_U3e_U3d)(S.toList_(stream), (lambda xs: IO(lambda: xs))))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def result(stream: T.Any) -> T.Any:  #62 (line in Coconut source)
    return _coconut_tail_call_of(unIO)((_coconut_op_U3e_U3e_U3e_U3d)(S.toList(stream), (lambda xs: IO(lambda: xs))))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(result)  #62 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def nested(stream: T.Any) -> T.Any:  #65 (line in Coconut source)
    return _coconut_tail_call_of((elems))(  #68 (line in Coconut source)
        (mapped)(S.toList, stream))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested)  #65 (line in Coconut source)


class Log():  #72 (line in Coconut source)
    """What has been done so far."""  #73 (line in Coconut source)

    def __init__(self) -> None:  #75 (line in Coconut source)
        self.ref = unIO(newIORef([]))  # NOQA (initialization)  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def add(self, x: T.Any) -> IO[T.Any]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(modifyIORef)(self.ref, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def done(self) -> _coconut.typing.Sequence[T.Any]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(readIORef(self.ref))  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def logged(xs: _coconut.typing.Iterable[T.Any], log: Log) -> Elems:  #83 (line in Coconut source)
    return _coconut_tail_call_of((S.chain))(log.add, S.each(xs))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged)  #83 (line in Coconut source)


def test_of() -> None:  #86 (line in Coconut source)
    assert show(Of(1, "a")) == '1 :> "a"'  #87 (line in Coconut source)
    assert show(Of(Just(1), Of(2, 3))) == "Just 1 :> (2 :> 3)"  #88 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Of(1, 2)) == Of(1, 3)  #89 (line in Coconut source)
    assert S.lazily(Of(1, 2)) == (1, 2)  #90 (line in Coconut source)
    assert S.mapOf((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), S.strictly((1, 2))) == Of(2, 2)  #91 (line in Coconut source)
    assert (S.fst_(Of(1, 2)), S.snd_(Of(1, 2))) == (1, 2)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_of)  #86 (line in Coconut source)


def test_do() -> None:  #95 (line in Coconut source)
    log = Log()  #96 (line in Coconut source)

    @do  #98 (line in Coconut source)
    async def program(n: int) -> Stream[Of[int, T.Any], str]:  #99 (line in Coconut source)
        await S.yield_(n)  #100 (line in Coconut source)
        await lift(log.add("between"))  #101 (line in Coconut source)
        await S.each([n + 1, n + 2])  #102 (line in Coconut source)
        await liftIO(log.add("after"))  #103 (line in Coconut source)
        return pure("done")  #104 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"int": lambda: int, "Stream": lambda: Stream, "Of": lambda: Of, "T": lambda: T, "str": lambda: str})  #98 (line in Coconut source)


    assert result(program(1)) == Of([1, 2, 3], "done")  #106 (line in Coconut source)
    assert log.done() == ["between", "after"]  #107 (line in Coconut source)
    assert elems((_coconut_op_U3e_U3e_U3e)(program(1), program(5))) == [1, 2, 3, 5, 6, 7]  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do)  #95 (line in Coconut source)


def test_making() -> None:  #111 (line in Coconut source)
    assert elems((S.take)(3, S.each(count()))) == [0, 1, 2]  #112 (line in Coconut source)
    assert elems((S.take)(4, S.iterate((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), 1))) == [1, 2, 4, 8]  #113 (line in Coconut source)
    assert elems((S.take)(3, S.iterateM((lambda x: IO(lambda: x * 2)), IO(lambda: 1)))) == [1, 2, 4]  #114 (line in Coconut source)
    assert elems((S.take)(2, S.repeat(1))) == elems(S.replicate(2, 1)) == [1, 1]  #115 (line in Coconut source)
    assert elems((S.take)(5, S.cycle(S.each([1, 2])))) == [1, 2, 1, 2, 1]  #116 (line in Coconut source)
    assert elems((S.take)(2, S.enumFrom(3))) == [3, 4]  #117 (line in Coconut source)
    assert elems((S.take)(3, S.enumFromThen(3, 5))) == [3, 5, 7]  #118 (line in Coconut source)
    assert elems(S.cons(0, S.each([1,]))) == [0, 1]  #119 (line in Coconut source)
    log = Log()  #120 (line in Coconut source)
    assert elems(S.replicateM(2, (_coconut_op_U3e_U3e_U3e)(log.add(1), IO(lambda: "x")))) == ["x", "x"]  #121 (line in Coconut source)
    assert log.done() == [1, 1]  #122 (line in Coconut source)
    assert result(S.unfoldr(lambda n: pure(Left("end") if n == 0 else Right((n, n - 1))), 3)) == Of([3, 2, 1], "end")  #123 (line in Coconut source)
    left = unIO(newIORef([Right(1), Right(2), Left("r")]))  #124 (line in Coconut source)
    pop = (_coconut_op_U3e_U3e_U3e_U3d)(readIORef(left), (lambda xs: (_coconut_op_U3e_U3e_U3e)(modifyIORef(left, (_coconut.operator.itemgetter((_coconut.slice(1, None))))), IO(lambda: xs[0]))))  #125 (line in Coconut source)
    assert result(S.untilLeft(pop)) == Of([1, 2], "r")  #126 (line in Coconut source)
    lines = unIO(newIORef([Just(1), Just(2), nothing]))  #127 (line in Coconut source)
    assert (  #128 (line in Coconut source)
        elems(S.reread(lambda ref: (_coconut_op_U3e_U3e_U3e_U3d)(readIORef(ref), (lambda xs: (_coconut_op_U3e_U3e_U3e)(modifyIORef(ref, (_coconut.operator.itemgetter((_coconut.slice(1, None))))), IO(lambda: xs[0])))), lines))  #129 (line in Coconut source)
        == [1, 2])  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making)  #111 (line in Coconut source)


def test_each_again() -> None:  #134 (line in Coconut source)
    once_only = S.each(iter([1, 2, 3]))  #135 (line in Coconut source)
    assert elems(once_only) == elems(once_only) == [1, 2, 3]  #136 (line in Coconut source)
    first, rest = unIO(S.next(once_only)).x  #137 (line in Coconut source)
    assert (first, elems(rest)) == (1, [2, 3])  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_each_again)  #134 (line in Coconut source)


def test_changing() -> None:  #141 (line in Coconut source)
    xs = S.each([1, 2, 3, 4])  #142 (line in Coconut source)
    assert elems((S.map)(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()), xs)) == [2, 4, 6, 8]  #143 (line in Coconut source)
    assert elems((S.mapM)(lambda x: IO(lambda: x * 2), xs)) == [2, 4, 6, 8]  #144 (line in Coconut source)
    assert elems((S.filter)(even, xs)) == elems((S.filterM)(lambda x: pure(even(x)), xs)) == [2, 4]  #145 (line in Coconut source)
    halves = lambda x: Just(x // 2) if even(x) else nothing  #146 (line in Coconut source)
    assert elems((S.mapMaybe)(halves, xs)) == elems((S.mapMaybeM)(_coconut_base_compose(halves, (pure, 0, False)), xs)) == [1, 2]  #147 (line in Coconut source)
    assert elems(S.catMaybes(S.each([Just(1), nothing, Just(2)]))) == [1, 2]  #148 (line in Coconut source)
    assert elems(S.concat(S.each([[1, 2], [], (3,)]))) == [1, 2, 3]  #149 (line in Coconut source)
    assert elems(S.sequence(S.each([IO(lambda: 1), IO(lambda: 2)]))) == [1, 2]  #150 (line in Coconut source)
    assert elems(S.for_(xs, lambda x: S.each([x,] * (x % 3)))) == [1, 2, 2, 4]  #151 (line in Coconut source)
    assert (  #152 (line in Coconut source)
        elems(S.with_(S.each([1, 2]), lambda x: Of(str(x), None)))  #153 (line in Coconut source)
        == elems(S.subst((lambda x: Of(str(x), None)), S.each([1, 2])))  #154 (line in Coconut source)
        == ["1", "2"])  #155 (line in Coconut source)
    assert elems(S.intersperse(0, xs)) == [1, 0, 2, 0, 3, 0, 4]  #157 (line in Coconut source)
    assert elems(S.show(xs)) == ["1", "2", "3", "4"]  #158 (line in Coconut source)
    assert elems((S.read)(S.each(["1", "x", "3"]))) == [1, 3]  #159 (line in Coconut source)
    assert elems(S.delay(0.001, xs)) == [1, 2, 3, 4]  #160 (line in Coconut source)
    assert elems(S.nubOrd(S.each("mississippi"))) == ["m", "i", "s", "p"]  #161 (line in Coconut source)
    assert elems(S.nubOrdOn((_coconut_complex_partial(_coconut.operator.mod, {1: 3}, 2, ())), xs)) == [1, 2, 3]  #162 (line in Coconut source)
# (these have the same hash)
    assert elems(S.nubInt(S.each([-1, -2, -1, -2]))) == [-1, -2]  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changing)  #141 (line in Coconut source)


def test_scans() -> None:  #167 (line in Coconut source)
    xs = S.each([1, 2, 3])  #168 (line in Coconut source)
    assert elems(S.scan((_coconut.operator.add), 0, ident, xs)) == [0, 1, 3, 6]  #169 (line in Coconut source)
    assert elems(S.scan(lambda acc, x: (x, *acc), (), len, xs)) == [0, 1, 2, 3]  #170 (line in Coconut source)
    assert elems(S.scanM(lambda acc, x: IO(lambda: acc + x), IO(lambda: 0), (lambda x: IO(lambda: x * 2)), xs)) == [0, 2, 6, 12]  #171 (line in Coconut source)
    assert elems(S.scanned((_coconut.operator.add), 0, ident, xs)) == [(1, 1), (2, 3), (3, 6)]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scans)  #167 (line in Coconut source)


def test_taking() -> None:  #175 (line in Coconut source)
    xs = S.each(range(1, 7))  #176 (line in Coconut source)
    assert elems(S.drop(4, xs)) == [5, 6]  #177 (line in Coconut source)
    assert elems(S.takeWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), xs)) == elems(S.takeWhileM((lambda x: IO(lambda: x < 3)), xs)) == [1, 2]  #178 (line in Coconut source)
    assert elems(S.dropWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 5}, 2, ())), xs)) == [5, 6]  #179 (line in Coconut source)
    front, rest = S.lazily(result(S.splitAt(2, xs)))  #180 (line in Coconut source)
    assert (front, elems(rest)) == ([1, 2], [3, 4, 5, 6])  #181 (line in Coconut source)
    low, high = S.lazily(result(S.span((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), xs)))  #182 (line in Coconut source)
    assert (low, elems(high)) == ([1, 2], [3, 4, 5, 6])  #183 (line in Coconut source)
    small, others = S.lazily(result(S.break_((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ())), xs)))  #184 (line in Coconut source)
    assert (small, elems(others)) == ([1, 2, 3, 4], [5, 6])  #185 (line in Coconut source)
    before, after = S.lazily(result(S.breakWhen((_coconut.operator.add), 0, ident, (_coconut_complex_partial(_coconut.operator.gt, {1: 10}, 2, ())), xs)))  #186 (line in Coconut source)
    assert (before, elems(after)) == ([1, 2, 3, 4], [5, 6])  #187 (line in Coconut source)
    assert unIO(S.uncons(S.each([]))) == nothing  #188 (line in Coconut source)
    assert unIO(S.next((S.drop)(1, (S.cons)(pure("r"), S.each([]))))) == Left(())  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_taking)  #175 (line in Coconut source)


def test_only_what_is_needed() -> None:  #192 (line in Coconut source)
    log = Log()  #193 (line in Coconut source)
    assert elems((S.take)(2, logged(count(), log))) == [0, 1]  #194 (line in Coconut source)
    assert log.done() == [0, 1]  #195 (line in Coconut source)
    found = Log()  #196 (line in Coconut source)
    assert unIO(S.any_((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())), logged(count(), found))) is True  #197 (line in Coconut source)
    assert found.done() == [0, 1, 2, 3]  #198 (line in Coconut source)
    drained = Log()  #199 (line in Coconut source)
    assert unIO((S.toList)((S.take)(2, logged(range(5), drained)))) == Of([0, 1], ())  #200 (line in Coconut source)
    rest = result(S.break_((_coconut_complex_partial(_coconut.operator.ge, {1: 2}, 2, ())), logged(range(5), drained))).rest  #201 (line in Coconut source)
    assert unIO(S.effects(rest)) == ()  #202 (line in Coconut source)
    assert drained.done() == [0, 1, 0, 1, 2, 3, 4]  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_only_what_is_needed)  #192 (line in Coconut source)


def test_folds() -> None:  #206 (line in Coconut source)
    xs = S.each([3, 1, 2])  #207 (line in Coconut source)
    assert unIO(S.sum(xs)) == Of(6, ())  #208 (line in Coconut source)
    assert (unIO(S.sum_(xs)), unIO(S.product_(xs)), unIO(S.length_(xs))) == (6, 6, 3)  #209 (line in Coconut source)
    assert (unIO(S.head_(xs)), unIO(S.last_(xs))) == (Just(3), Just(2))  #210 (line in Coconut source)
    assert (unIO(S.maximum_(xs)), unIO(S.minimum_(xs)), unIO(S.minimum_(S.each([])))) == (Just(3), Just(1), nothing)  #211 (line in Coconut source)
    assert (unIO(S.all_((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), xs)), unIO(S.any_((_coconut_complex_partial(_coconut.operator.gt, {1: 3}, 2, ())), xs))) == (True, False)  #212 (line in Coconut source)
    assert (unIO(S.elem(1, xs)), unIO(S.notElem(1, xs))) == (Of(True, ()), Of(False, ()))  #213 (line in Coconut source)
    assert unIO(S.foldMap_(show, xs)) == "312"  #214 (line in Coconut source)
    assert unIO(S.mconcat(S.each(["a", "b"]))) == Of("ab", ())  #215 (line in Coconut source)
    assert unIO(S.foldM_(lambda acc, x: IO(lambda: acc - x), IO(lambda: 0), pure, xs)) == -6  #216 (line in Coconut source)
    assert unIO(S.foldM(lambda acc, x: IO(lambda: acc - x), IO(lambda: 0), pure, xs)) == Of(-6, ())  #217 (line in Coconut source)
    log = Log()  #218 (line in Coconut source)
    assert unIO(S.foldrM(lambda x, rest: (_coconut_op_U3e_U3e_U3e)(log.add(x), rest), xs)) == ()  #219 (line in Coconut source)
    assert unIO(S.mapM_(log.add, xs)) == ()  #220 (line in Coconut source)
    assert log.done() == [3, 1, 2, 3, 1, 2]  #221 (line in Coconut source)
    assert list(P.toList(S.foldrT(lambda x, rest: (_coconut_op_U3e_U3e_U3e)(pipes_yield(x), rest), xs))) == [3, 1, 2]  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #206 (line in Coconut source)


def test_copies() -> None:  #225 (line in Coconut source)
    xs = S.each(range(1, 11))  #226 (line in Coconut source)
    assert unIO((S.product)((S.sum)((S.copy)(xs)))) == Of(3628800, Of(55, ()))  #227 (line in Coconut source)
    assert unIO((S.toList)((S.store)(S.length, (S.store)(S.sum, xs)))) == Of(list(range(1, 11)), Of(10, Of(55, ())))  #228 (line in Coconut source)
# the actions are only run once
    log = Log()  #230 (line in Coconut source)
    assert unIO((S.toList)((S.toList)((S.copy)(logged([1, 2], log))))) == Of([1, 2], Of([1, 2], ()))  #231 (line in Coconut source)
    assert log.done() == [1, 2]  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_copies)  #225 (line in Coconut source)


def test_two_kinds() -> None:  #235 (line in Coconut source)
    mixed = S.each([Left(1), Right("a"), Left(2), Right("b")])  #236 (line in Coconut source)
    assert unIO((S.toList)((S.toList)((S.partitionEithers)(mixed)))) == Of(["a", "b"], Of([1, 2], ()))  #237 (line in Coconut source)
    assert unIO((S.toList)((S.toList)((S.partition)(even, S.each(range(6)))))) == Of([1, 3, 5], Of([0, 2, 4], ()))  #238 (line in Coconut source)
    assert unIO((S.toList)((S.toList)((S.unzip)(S.each([(1, "a"), (2, "b")]))))) == Of(["a", "b"], Of([1, 2], ()))  #239 (line in Coconut source)
    sums = maps(_coconut_partial(S.distinguish, even), S.each([1, 3, 2, 4, 5]))  #240 (line in Coconut source)
    assert elems(maps(S.sumToEither, sums)) == [Left(1), Left(3), Right(2), Right(4), Left(5)]  #241 (line in Coconut source)
    assert elems(maps(S.sumToEither, unseparate(separate(sums)))) == elems(maps(S.sumToEither, sums))  #242 (line in Coconut source)
    assert S.composeToSum(S.sumToCompose(InR(Of(1, 2)))) == InR(Of(1, 2))  #243 (line in Coconut source)
    assert S.eitherToSum(Of(Left(1), 2)) == InL(Of(1, 2))  #244 (line in Coconut source)
    assert S.switch(InL(1)) == InR(1)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_two_kinds)  #235 (line in Coconut source)


def test_groups() -> None:  #248 (line in Coconut source)
    sums = maps(_coconut_partial(S.distinguish, even), S.each([1, 3, 2, 4, 5]))  #249 (line in Coconut source)
    assert elems((mapped)(S.toList, (maps)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), groups(sums)))) == [[1, 3], [2, 4], [5,]]  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_groups)  #248 (line in Coconut source)


def test_several() -> None:  #253 (line in Coconut source)
    xs = S.each([1, 2, 3])  #254 (line in Coconut source)
    ys = S.each("ab")  #255 (line in Coconut source)
    assert elems(S.zip(xs, ys)) == [(1, "a"), (2, "b")]  #256 (line in Coconut source)
    assert elems(S.zipWith(lambda x, y: y * x, xs, ys)) == ["a", "bb"]  #257 (line in Coconut source)
    assert elems(S.zip3(xs, ys, S.repeat(0))) == [(1, "a", 0), (2, "b", 0)]  #258 (line in Coconut source)
    assert elems(S.zipWith3(lambda x, y, z: y * x + z, xs, ys, S.repeat("!"))) == ["a!", "bb!"]  #259 (line in Coconut source)
    assert result(S.merge((_coconut_op_U3e_U3e_U3e)(S.each([1, 3, 5]), pure("x")), (_coconut_op_U3e_U3e_U3e)(S.each([2, 3, 4, 6]), pure("y")))) == Of(  #260 (line in Coconut source)
        [1, 2, 3, 3, 4, 5, 6], ("x", "y"))  #261 (line in Coconut source)
    assert elems(S.mergeOn((_coconut_partial((_coconut_minus), 0)), S.each([3, 1]), S.each([2,]))) == [3, 2, 1]  #263 (line in Coconut source)
    assert elems(S.mergeBy(comparing(len), S.each(["a", "ccc"]), S.each(["b", "dd"]))) == ["a", "b", "dd", "ccc"]  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several)  #253 (line in Coconut source)


def test_windows() -> None:  #267 (line in Coconut source)
    assert elems(S.slidingWindow(2, S.each([1, 2, 3]))) == [(1, 2), (2, 3)]  #268 (line in Coconut source)
    assert elems(S.slidingWindow(4, S.each([1, 2]))) == [(1, 2),]  #269 (line in Coconut source)
    assert elems(S.slidingWindow(4, S.each([]))) == [(),]  #270 (line in Coconut source)
    xs = S.each([3, 1, 4, 1, 5, 9, 2])  #271 (line in Coconut source)
    assert elems(S.slidingWindowMin(3, xs)) == [1, 1, 1, 1, 2]  #272 (line in Coconut source)
    assert elems(S.slidingWindowMax(3, xs)) == [4, 4, 5, 9, 9]  #273 (line in Coconut source)
    assert elems(S.slidingWindowMin(9, xs)) == [1,]  #274 (line in Coconut source)
    assert elems(S.slidingWindowMin(3, S.each([]))) == []  #275 (line in Coconut source)
    words = S.each(["ab", "cd", "e", "f"])  #276 (line in Coconut source)
    assert elems(S.slidingWindowMinOn(len, 2, words)) == ["ab", "e", "e"]  #277 (line in Coconut source)
    assert elems(S.slidingWindowMaxOn(len, 2, words)) == ["cd", "cd", "f"]  #278 (line in Coconut source)
    assert elems(S.slidingWindowMinBy(compare, 2, S.each([2, 1, 3]))) == [1, 1]  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_windows)  #267 (line in Coconut source)


def test_streams_of_streams() -> None:  #282 (line in Coconut source)
    xs = S.each(range(1, 8))  #283 (line in Coconut source)
    assert nested(chunksOf(3, xs)) == [[1, 2, 3], [4, 5, 6], [7,]]  #284 (line in Coconut source)
    assert elems(concats(chunksOf(3, xs))) == list(range(1, 8))  #285 (line in Coconut source)
    assert elems(mapped(S.sum, chunksOf(3, xs))) == [6, 15, 7]  #286 (line in Coconut source)
    assert elems(intercalates(S.each([0, 0]), chunksOf(3, xs))) == [1, 2, 3, 0, 0, 4, 5, 6, 0, 0, 7]  #287 (line in Coconut source)
    assert nested(S.group(S.each("aabccc"))) == [["a", "a"], ["b",], ["c", "c", "c"]]  #288 (line in Coconut source)
    assert nested(S.groupBy(lambda x, y: y > x, S.each([1, 2, 5, 1, 3]))) == [[1, 2, 5], [1, 3]]  #289 (line in Coconut source)
    assert nested(S.split(0, S.each([1, 2, 0, 0, 3, 0]))) == [[1, 2], [3,]]  #290 (line in Coconut source)
    assert nested(S.breaks(even, S.each([1, 3, 2, 5, 4, 4]))) == [[1, 3], [5,]]  #291 (line in Coconut source)
    assert elems((concats)(takes(1, chunksOf(2, xs)))) == [1, 2]  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streams_of_streams)  #282 (line in Coconut source)


def test_general() -> None:  #295 (line in Coconut source)
    assert elems(yields(Of(1, "r"))) == [1,]  #296 (line in Coconut source)
    assert elems(wrap(Of(1, S.each([2,])))) == [1, 2]  #297 (line in Coconut source)
    assert elems(effect(IO(lambda: S.each([1,])))) == [1,]  #298 (line in Coconut source)
    assert elems(replicates(2, Of("a", ()))) == ["a", "a"]  #299 (line in Coconut source)
    assert elems(takes(2, repeatsM(IO(lambda: Of(1, ()))))) == [1, 1]  #300 (line in Coconut source)
    assert result(unfold((lambda n: pure(Left("r") if n == 0 else Right(Of(n, n - 1)))), 2)) == Of([2, 1], "r")  #301 (line in Coconut source)
    assert result(cutoff(2, S.each([1,]))) == Of([1,], Just(()))  #302 (line in Coconut source)
    assert result(cutoff(1, S.each([1, 2]))) == Of([1,], nothing)  #303 (line in Coconut source)
    tries = unIO(newIORef([nothing, Just("found")]))  #304 (line in Coconut source)
    attempt = (_coconut_op_U3e_U3e_U3e_U3d)(readIORef(tries), (lambda xs: (_coconut_op_U3e_U3e_U3e)(modifyIORef(tries, (_coconut.operator.itemgetter((_coconut.slice(1, None))))), IO(lambda: xs[0]))))  #305 (line in Coconut source)
    assert unIO(run(untilJust(attempt))) == "found"  #306 (line in Coconut source)
    assert elems(zipsWith(lambda f, g: Of(f.elem + g.elem, (f.rest, g.rest)), S.each([1, 2]), S.each([10, 20]))) == [  #307 (line in Coconut source)
        11, 22]  #308 (line in Coconut source)
    assert elems(interleaves(S.each("ab"), S.each("cd"))) == ["ac", "bd"]  #310 (line in Coconut source)
    paired = zips(S.each([1, 2]), S.each("ab"))  #311 (line in Coconut source)
    assert unIO((S.toList)((S.toList)((unzips)(paired)))) == Of(["a", "b"], Of([1, 2], ()))  #312 (line in Coconut source)
    assert elems(decompose(maps(lambda layer: Compose(IO(lambda: layer)), S.each([1, 2])))) == [1, 2]  #313 (line in Coconut source)
    assert destroy(S.each([1, 2, 3]), (lambda layer: layer.elem + layer.rest), runIdentity, const(0)) == 6  #314 (line in Coconut source)
    log = Log()  #315 (line in Coconut source)
    unIO(iterT(lambda layer: (_coconut_op_U3e_U3e_U3e)(log.add(layer.elem), layer.rest), S.each([1, 2])))  #316 (line in Coconut source)
    unIO(mapsM_(lambda layer: (_coconut_op_U3e_U3e_U3e)(log.add(layer.elem), pure(layer.rest)), S.each([3,])))  #317 (line in Coconut source)
    assert log.done() == [1, 2, 3]  #318 (line in Coconut source)
    copied = expand(lambda p, layer: Of(layer.elem, p(Of(layer.elem, layer.rest))), S.each([1, 2]))  #319 (line in Coconut source)
    assert unIO((S.toList)((S.toList)(copied))) == Of([1, 2], Of([1, 2], ()))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_general)  #295 (line in Coconut source)


def test_other_monads() -> None:  #323 (line in Coconut source)
    counting = (S.mapM)(lambda x: (_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), get), S.each([1, 2, 3]))  #324 (line in Coconut source)
    assert runState(S.toList_(counting), 10) == ([11, 13, 16], 16)  #325 (line in Coconut source)
    doubled = hoist(lambda m: (_coconut_op_U3e_U3e_U3e_U3d)(m, (lambda x: IO(lambda: x))), (S.mapM)(lambda x: IO(lambda: x * 2), S.each([1,])))  #326 (line in Coconut source)
    assert elems(doubled) == [2,]  #327 (line in Coconut source)
    log = Log()  #328 (line in Coconut source)
    wrapped = S.wrapEffect(log.add("before"), (lambda _: log.add("after")), logged([1,], log))  #329 (line in Coconut source)
    assert elems(wrapped) == [1,]  #330 (line in Coconut source)
    assert log.done() == ["before", 1, "after", "before", "after"]  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_monads)  #323 (line in Coconut source)


def test_stack_safe() -> None:  #334 (line in Coconut source)
    n = 20000  #335 (line in Coconut source)
    xs = (  #336 (line in Coconut source)
        (S.map)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()),  #340 (line in Coconut source)
        (S.filter)(even,  #339 (line in Coconut source)
        (S.mapM)(lambda x: IO(lambda: x + 1),  #338 (line in Coconut source)
        S.each(range(n))))))  #337 (line in Coconut source)
    assert unIO(S.length_(xs)) == n // 2  #342 (line in Coconut source)
    assert unIO(S.sum_(S.for_(S.each(range(n)), S.yield_))) == n * (n - 1) // 2  #343 (line in Coconut source)
    assert unIO(S.length_(S.nubOrd(S.each(range(n))))) == n  #344 (line in Coconut source)
    assert unIO(S.length_(S.filter(const(False), S.each(range(n))))) == 0  #345 (line in Coconut source)

    @do  #347 (line in Coconut source)
    async def count_down(k: int) -> Elems:  #348 (line in Coconut source)
        if k == 0:  #349 (line in Coconut source)
            return pure(())  #350 (line in Coconut source)
        await S.yield_(k)  #351 (line in Coconut source)
        return count_down(k - 1)  #352 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_down, None, lambda: {"int": lambda: int, "Elems": lambda: Elems})  #347 (line in Coconut source)


    assert unIO(S.length_(count_down(5000))) == 5000  #354 (line in Coconut source)
    left_nested = reduce(lambda s, _: (_coconut_op_U3e_U3e_U3e)(s, S.yield_(1)), range(3000), S.each([]))  #355 (line in Coconut source)
    assert unIO(S.length_(left_nested)) == 3000  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stack_safe)  #334 (line in Coconut source)


def test_files(tmp_path: T.Any, capsys: T.Any) -> None:  #359 (line in Coconut source)
    path = str(tmp_path / "lines.txt")  #360 (line in Coconut source)
    unIO(S.writeFile(path, S.each(["a", "b", "c"])))  #361 (line in Coconut source)
    assert unIO(S.readFile(path, S.toList_)) == ["a", "b", "c"]  #362 (line in Coconut source)
    assert unIO(S.readFile(path, _coconut_base_compose(_coconut_partial(S.take, 2), (S.toList_, 0, False)))) == ["a", "b"]  #363 (line in Coconut source)
    copy = str(tmp_path / "copy.txt")  #364 (line in Coconut source)
    xs = S.each(["a", "b", "a"])  #365 (line in Coconut source)
    assert unIO((runResourceT)((S.writeFile)(path, (S.nubOrd)((S.store)(_coconut_partial(S.writeFile, copy), xs))))) == ()  #366 (line in Coconut source)
    assert (unIO(S.readFile(path, S.toList_)), unIO(S.readFile(copy, S.toList_))) == (["a", "b"], ["a", "b", "a"])  #367 (line in Coconut source)
    unIO(S.stdoutLn(S.each(["x", "y"])))  #368 (line in Coconut source)
    unIO(S.print(S.each(["x", 1])))  #369 (line in Coconut source)
    assert capsys.readouterr().out == 'x\ny\n"x"\n1\n'  #370 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #359 (line in Coconut source)
