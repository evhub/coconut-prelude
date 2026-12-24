#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf327626e

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Criterion/Measurement/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.Measurement.Types: benchmarks, and what's measured of them (from the
criterion-measurement package).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import itertools as _it  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.DeepSeq import rnf  #13 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #14 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #15 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #15 (line in Coconut source)
from prelude.Data.Vector import Vector  #16 (line in Coconut source)
from prelude.Data.Vector import fromList  #16 (line in Coconut source)


# Benchmarks:


class Benchmarkable(_coconut.typing.NamedTuple("Benchmarkable", [("allocEnv", '_coconut.typing.Callable[[int], IO[T.Any]]'), ("cleanEnv", '_coconut.typing.Callable[[int, T.Any], IO[T.Any]]'), ("runRepeatedly", '_coconut.typing.Callable[[T.Any, int], IO[T.Any]]'), ("perRun", 'bool')])):  #22 (line in Coconut source)
    """
    data Benchmarkable = forall a. NFData a => Benchmarkable
      { allocEnv :: Int64 -> IO a, cleanEnv :: Int64 -> a -> IO ()
      , runRepeatedly :: a -> Int64 -> IO (), perRun :: Bool }
    -- something to run a number of times. Make one with nf, whnf, nfIO, ...
    """  #33 (line in Coconut source)


    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('allocEnv', 'cleanEnv', 'runRepeatedly', 'perRun')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        allocEnv: _coconut.typing.Callable[[int], IO[T.Any]]  #22 (line in Coconut source)
        cleanEnv: _coconut.typing.Callable[[int, T.Any], IO[T.Any]]  #22 (line in Coconut source)
        runRepeatedly: _coconut.typing.Callable[[T.Any, int], IO[T.Any]]  #22 (line in Coconut source)
        perRun: bool  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (allocEnv, cleanEnv, runRepeatedly, perRun,) = _coconut.data_field_getters(4)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    def __new__(cls,  #22 (line in Coconut source)
        allocEnv: _coconut.typing.Callable[[int], IO[T.Any]],  #23 (line in Coconut source)
        cleanEnv: _coconut.typing.Callable[[int, T.Any], IO[T.Any]],  #24 (line in Coconut source)
        runRepeatedly: _coconut.typing.Callable[[T.Any, int], IO[T.Any]],  #25 (line in Coconut source)
        perRun: bool=False):  #26 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (allocEnv, cleanEnv, runRepeatedly, perRun))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #22 (line in Coconut source)
        _field_defaults = {"perRun": __new__.__defaults__[0]}  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('allocEnv', 'cleanEnv', 'runRepeatedly', 'perRun'))  #22 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def _nothing_to_do(*_: T.Any) -> IO[Unit]:  #36 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_to_do)  #36 (line in Coconut source)


def toBenchmarkable(run: _coconut.typing.Callable[[int], IO[T.Any]]) -> Benchmarkable:  #39 (line in Coconut source)
    """
    toBenchmarkable :: (Int64 -> IO ()) -> Benchmarkable
    -- run(n) has to do it n times
    """  #43 (line in Coconut source)
    return Benchmarkable(_nothing_to_do, _nothing_to_do, lambda _, n: run(n))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBenchmarkable)  #39 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def whnf(func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], x: _coconut_typevar_A_0) -> Benchmarkable:  #47 (line in Coconut source)
    """
    whnf :: (a -> b) -> a -> Benchmarkable
    -- func(x), which might return something lazy
    """  #51 (line in Coconut source)
# (map and repeat call it without any of the interpreter's steps in between)
    return _coconut_tail_call_of(toBenchmarkable)(lambda n: IO(lambda: consume(map(func, _it.repeat(x, n)))))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnf)  #47 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def nf(func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], x: _coconut_typevar_A_1) -> Benchmarkable:  #56 (line in Coconut source)
    """
    nf :: NFData b => (a -> b) -> a -> Benchmarkable
    -- func(x), and evaluating all of what it returns (see Control.DeepSeq)
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(whnf)(_coconut_base_compose(func, (rnf, 0, False)), x)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nf)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def whnfIO(io: IO[T.Any]) -> Benchmarkable:  #64 (line in Coconut source)
    """
    whnfIO :: IO a -> Benchmarkable
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(toBenchmarkable)(lambda n: replicateM_(n, io))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnfIO)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def nfIO(io: IO[T.Any]) -> Benchmarkable:  #71 (line in Coconut source)
    """
    nfIO :: NFData a => IO a -> Benchmarkable
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(whnfIO)((fmap)(rnf, io))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfIO)  #71 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def whnfAppIO(func: _coconut.typing.Callable[[_coconut_typevar_A_2], IO[T.Any]], x: _coconut_typevar_A_2) -> Benchmarkable:  #78 (line in Coconut source)
    """
    whnfAppIO :: (a -> IO b) -> a -> Benchmarkable
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(whnfIO)((bind)(IO.__pure__(x), func))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnfAppIO)  #78 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def nfAppIO(func: _coconut.typing.Callable[[_coconut_typevar_A_3], IO[T.Any]], x: _coconut_typevar_A_3) -> Benchmarkable:  #85 (line in Coconut source)
    """
    nfAppIO :: NFData b => (a -> IO b) -> a -> Benchmarkable
    -- nfIO(func(x)), calling func each time
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(nfIO)((bind)(IO.__pure__(x), func))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfAppIO)  #85 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #93 (line in Coconut source)

def perBatchEnvWithCleanup(  #93 (line in Coconut source)
    alloc: _coconut.typing.Callable[[int], IO[_coconut_typevar_A_4]],  #94 (line in Coconut source)
    clean: _coconut.typing.Callable[[int, _coconut_typevar_A_4], IO[T.Any]],  #95 (line in Coconut source)
    work: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[T.Any]]  #96 (line in Coconut source)
    ) -> Benchmarkable:  #97 (line in Coconut source)
    """
    perBatchEnvWithCleanup :: (NFData env, NFData b)
      => (Int64 -> IO env) -> (Int64 -> env -> IO ()) -> (env -> IO b) -> Benchmarkable
    """  #101 (line in Coconut source)
    return Benchmarkable(alloc, clean, lambda x, n: replicateM_(n, (fmap)(rnf, work(x))))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perBatchEnvWithCleanup)  #93 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def perBatchEnv(alloc: _coconut.typing.Callable[[int], IO[_coconut_typevar_A_5]], work: _coconut.typing.Callable[[_coconut_typevar_A_5], IO[T.Any]]) -> Benchmarkable:  #105 (line in Coconut source)
    """
    perBatchEnv :: (NFData env, NFData b) => (Int64 -> IO env) -> (env -> IO b) -> Benchmarkable
    -- something that uses up what alloc makes for a number of runs, whose
    --  time isn't counted:
    --  perBatchEnv(n => newQueue(range(n)), queue => pop(queue))
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(perBatchEnvWithCleanup)(alloc, _nothing_to_do, work)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perBatchEnv)  #105 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def perRunEnvWithCleanup(  #115 (line in Coconut source)
    alloc: IO[_coconut_typevar_A_6],  #116 (line in Coconut source)
    clean: _coconut.typing.Callable[[_coconut_typevar_A_6], IO[T.Any]],  #117 (line in Coconut source)
    work: _coconut.typing.Callable[[_coconut_typevar_A_6], IO[T.Any]]  #118 (line in Coconut source)
    ) -> Benchmarkable:  #119 (line in Coconut source)
    """
    perRunEnvWithCleanup :: (NFData env, NFData b)
      => IO env -> (env -> IO ()) -> (env -> IO b) -> Benchmarkable
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(perBatchEnvWithCleanup(lambda _: alloc, lambda _, x: clean(x), work)._replace)(perRun=True)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perRunEnvWithCleanup)  #115 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def perRunEnv(alloc: IO[_coconut_typevar_A_7], work: _coconut.typing.Callable[[_coconut_typevar_A_7], IO[T.Any]]) -> Benchmarkable:  #127 (line in Coconut source)
    """
    perRunEnv :: (NFData env, NFData b) => IO env -> (env -> IO b) -> Benchmarkable
    -- something that uses up what alloc makes each time. Only for what takes
    --  much longer than looking at the clock:
    --  perRunEnv(shuffled(10**5), xs => sort(xs))
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(perRunEnvWithCleanup)(alloc, _nothing_to_do, work)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perRunEnv)  #127 (line in Coconut source)


class FakeEnvironment():  #137 (line in Coconut source)
    """
    What the function given to env gets while only the benchmarks' names are
    looked for: its attributes, items, and results are all the same.
    """  #141 (line in Coconut source)

    def __getattr__(self, name: str) -> FakeEnvironment:  #143 (line in Coconut source)
        if name.startswith("__") and name.endswith("__"):  #144 (line in Coconut source)
            raise AttributeError(name)  #145 (line in Coconut source)
        return self  #146 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> FakeEnvironment:  #148 (line in Coconut source)
        return self  #148 (line in Coconut source)


    def __call__(self, *_: T.Any, **_kwargs: T.Any) -> FakeEnvironment:  #150 (line in Coconut source)
        return self  #150 (line in Coconut source)


    def __iter__(self) -> T.Any:  #152 (line in Coconut source)
        raise TypeError(  #153 (line in Coconut source)
            "an environment isn't there yet when its benchmarks are listed, so it can't be taken apart: get its parts"  #154 (line in Coconut source)
            + " where they're used, with e[0] or e.name")  #155 (line in Coconut source)


    def __repr__(self) -> str:  #158 (line in Coconut source)
        return ("Criterion attempted to retrieve a non-existent environment!")  #159 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #158 (line in Coconut source)

fakeEnvironment: T.Any = FakeEnvironment()  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)


class _coconut_union_Benchmark(_coconut.union_base):  #166 (line in Coconut source)
    """
    data Benchmark where
      Environment :: NFData env => IO env -> (env -> IO a) -> (env -> Benchmark) -> Benchmark
      Benchmark :: String -> Benchmarkable -> Benchmark
      BenchGroup :: String -> [Benchmark] -> Benchmark
    -- one or more of them (whose second kind is called Bench here)
    """  #173 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    if TYPE_CHECKING:  #166 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Environment], _coconut.typing.Type[Bench], _coconut.typing.Type[BenchGroup]], ...]]'  #166 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Benchmark]]'  #166 (line in Coconut source)
    else:  #166 (line in Coconut source)
        _coconut_union_variants = ('Environment', 'Bench', 'BenchGroup')  #166 (line in Coconut source)

    if TYPE_CHECKING:  #183 (line in Coconut source)
        def __show__(self: Benchmark) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #183 (line in Coconut source)
                if _coconut.isinstance(self, Environment) or _coconut.isinstance(self, Bench) or _coconut.isinstance(self, BenchGroup):  #183 (line in Coconut source)
                    pass  #183 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #183 (line in Coconut source)
            if _coconut.isinstance(self, Environment):  #185 (line in Coconut source)
                func = self.func  #185 (line in Coconut source)
                return ("Environment _ _" + func(fakeEnvironment).__show__())  #186 (line in Coconut source)
            if _coconut.isinstance(self, Bench):  #188 (line in Coconut source)
                _coconut_case_name_0 = self.name  #188 (line in Coconut source)
                return f'Benchmark "{_coconut_case_name_0}"'  #188 (line in Coconut source)
            if _coconut.isinstance(self, BenchGroup):  #189 (line in Coconut source)
                _coconut_case_name_1 = self.name  #189 (line in Coconut source)
                return f'BenchGroup "{_coconut_case_name_1}"'  #189 (line in Coconut source)


            raise _coconut.NotImplementedError  #183 (line in Coconut source)
    else:  #183 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #183 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #183 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #183 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #183 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
            if not _coconut_match_check_0:  #185 (line in Coconut source)
                if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #185 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Environment):  #185 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Environment and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Environment, 'Environment', 3)  #185 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #185 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_1[2]  #185 (line in Coconut source)
                            if not _coconut_match_kwargs:  #185 (line in Coconut source)
                                _coconut_match_check_0 = True  #185 (line in Coconut source)
                if _coconut_match_check_0:  #185 (line in Coconut source)
                    func = _coconut_match_set_name_func  #185 (line in Coconut source)

                    return ("Environment _ _" + func(fakeEnvironment).__show__())  #186 (line in Coconut source)

            if not _coconut_match_check_0:  #188 (line in Coconut source)
                if _coconut_match_args_len == 1:  #188 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #188 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Bench):  #188 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Bench and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Bench, 'Bench', 2)  #188 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #188 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_3[0]  #188 (line in Coconut source)
                            if not _coconut_match_kwargs:  #188 (line in Coconut source)
                                _coconut_match_check_0 = True  #188 (line in Coconut source)
                if _coconut_match_check_0:  #188 (line in Coconut source)
                    name = _coconut_match_set_name_name  #188 (line in Coconut source)

                    return f'Benchmark "{name}"'  #188 (line in Coconut source)

            if not _coconut_match_check_0:  #189 (line in Coconut source)
                if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #189 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, BenchGroup):  #189 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is BenchGroup and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, BenchGroup, 'BenchGroup', 2)  #189 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #189 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #189 (line in Coconut source)
                            if not _coconut_match_kwargs:  #189 (line in Coconut source)
                                _coconut_match_check_0 = True  #189 (line in Coconut source)
                if _coconut_match_check_0:  #189 (line in Coconut source)
                    name = _coconut_match_set_name_name  #189 (line in Coconut source)

                    return f'BenchGroup "{name}"'  #189 (line in Coconut source)



            if _coconut_match_check_0 is False:  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #166 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Benchmark'))(_coconut_union_Benchmark)  #166 (line in Coconut source)
class Environment(_coconut_union_Benchmark, _coconut.typing.NamedTuple("Environment", [("setup", 'IO[T.Any]'), ("cleanup", '_coconut.typing.Callable[[T.Any], IO[T.Any]]'), ("func", '_coconut.typing.Callable[[T.Any], Benchmark]')]), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('setup', 'cleanup', 'func')  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        setup: IO[T.Any]  #174 (line in Coconut source)
        cleanup: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #174 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], Benchmark]  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (setup, cleanup, func,) = _coconut.data_field_getters(3)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('setup', 'cleanup', 'func'))  #174 (line in Coconut source)
class Bench(_coconut_union_Benchmark, _coconut.typing.NamedTuple("Bench", [("name", 'str'), ("run", 'Benchmarkable')]), _coconut.union_variant):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('name', 'run')  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        name: str  #179 (line in Coconut source)
        run: Benchmarkable  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, run,) = _coconut.data_field_getters(2)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'run'))  #179 (line in Coconut source)
class BenchGroup(_coconut_union_Benchmark, _coconut.typing.NamedTuple("BenchGroup", [("name", 'str'), ("benchmarks", 'T.Tuple[Benchmark, ...]')]), _coconut.union_variant):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ('name', 'benchmarks')  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        name: str  #180 (line in Coconut source)
        benchmarks: T.Tuple[Benchmark, ...]  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, benchmarks,) = _coconut.data_field_getters(2)  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'benchmarks'))  #180 (line in Coconut source)

if TYPE_CHECKING:  #166 (line in Coconut source)
    Benchmark = Environment | Bench | BenchGroup  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    _coconut_union_Benchmark.__union_variants__ = (Environment, Bench, BenchGroup)  #166 (line in Coconut source)
    _coconut_union_Benchmark.__union__ = _coconut_union_Benchmark  #166 (line in Coconut source)
    Benchmark = _coconut_union_Benchmark  #166 (line in Coconut source)

def bench(name: str, run: Benchmarkable) -> Benchmark:  #192 (line in Coconut source)
    """
    bench :: String -> Benchmarkable -> Benchmark
    """  #195 (line in Coconut source)
    return Bench(name, run)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bench)  #192 (line in Coconut source)


def bgroup(name: str, benchmarks: _coconut.typing.Iterable[Benchmark]) -> Benchmark:  #199 (line in Coconut source)
    """
    bgroup :: String -> [Benchmark] -> Benchmark
    """  #202 (line in Coconut source)
    return BenchGroup(name, tuple(benchmarks))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgroup)  #199 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #206 (line in Coconut source)

def envWithCleanup(  #206 (line in Coconut source)
    setup: IO[_coconut_typevar_A_8],  #207 (line in Coconut source)
    cleanup: _coconut.typing.Callable[[_coconut_typevar_A_8], IO[T.Any]],  #208 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_8], Benchmark]  #209 (line in Coconut source)
    ) -> Benchmark:  #210 (line in Coconut source)
    """
    envWithCleanup :: NFData env => IO env -> (env -> IO a) -> (env -> Benchmark) -> Benchmark
    """  #213 (line in Coconut source)
    return Environment(setup, cleanup, func)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envWithCleanup)  #206 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def env(setup: IO[_coconut_typevar_A_9], func: _coconut.typing.Callable[[_coconut_typevar_A_9], Benchmark]) -> Benchmark:  #217 (line in Coconut source)
    """
    env :: NFData env => IO env -> (env -> Benchmark) -> Benchmark
    -- benchmarks that need something that shouldn't be timed:

        env(readFile("words"), words => bgroup("words", [
            bench("sort", nf(sorted, words)),
            bench("length", nf(len, words)),
        ]))

    -- func is also called without it, to find out the benchmarks' names (which
    --  is why it's a lazy pattern in Haskell), with something whose attributes
    --  and items are more of the same: so the names can't depend on it, and it
    --  should only be used in the benchmarks
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(envWithCleanup)(setup, _nothing_to_do, func)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(env)  #217 (line in Coconut source)


def addPrefix(prefix: str, name: str) -> str:  #235 (line in Coconut source)
    """
    addPrefix :: String -> String -> String
    """  #238 (line in Coconut source)
    return f"{prefix}/{name}" if prefix else name  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPrefix)  #235 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def benchNames(benchmark: Benchmark) -> T.List[str]:  #242 (line in Coconut source)
        """
    benchNames :: Benchmark -> [String]
    -- with their groups' names: ["fib/10", "fib/20"]
    """  #242 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #242 (line in Coconut source)
            if _coconut.isinstance(benchmark, Environment) or _coconut.isinstance(benchmark, Bench) or _coconut.isinstance(benchmark, BenchGroup):  #242 (line in Coconut source)
                pass  #242 (line in Coconut source)
            else:  #242 (line in Coconut source)
                _coconut.match_must_be_total(benchmark)  #242 (line in Coconut source)
        if _coconut.isinstance(benchmark, Environment):  #248 (line in Coconut source)
            func = benchmark.func  #248 (line in Coconut source)
            return benchNames(func(fakeEnvironment))  #248 (line in Coconut source)
        if _coconut.isinstance(benchmark, Bench):  #249 (line in Coconut source)
            _coconut_case_name_2 = benchmark.name  #249 (line in Coconut source)
            return [_coconut_case_name_2,]  #249 (line in Coconut source)
        if _coconut.isinstance(benchmark, BenchGroup):  #250 (line in Coconut source)
            _coconut_case_name_3 = benchmark.name  #250 (line in Coconut source)
            benchmarks = benchmark.benchmarks  #250 (line in Coconut source)
            return [addPrefix(_coconut_case_name_3, x) for b in benchmarks for x in benchNames(b)]  #251 (line in Coconut source)


# Measurements:


        raise _coconut.NotImplementedError  #242 (line in Coconut source)
else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('1 benchmark', {"benchmark": 'Benchmark', "return": 'T.List[str]'})  #242 (line in Coconut source)
    def benchNames(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)
        """
    benchNames :: Benchmark -> [String]
    -- with their groups' names: ["fib/10", "fib/20"]
    """  #242 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #242 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #242 (line in Coconut source)
        while True:  #242 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #242 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
            if not _coconut_match_check_1:  #248 (line in Coconut source)
                if _coconut_match_args_len == 1:  #248 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #248 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Environment):  #248 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Environment and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, Environment, 'Environment', 3)  #248 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #248 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_7[2]  #248 (line in Coconut source)
                            if not _coconut_match_kwargs:  #248 (line in Coconut source)
                                _coconut_match_check_1 = True  #248 (line in Coconut source)
                if _coconut_match_check_1:  #248 (line in Coconut source)
                    func = _coconut_match_set_name_func  #248 (line in Coconut source)

                    try:  #248 (line in Coconut source)
                        _coconut_tre_check_0 = benchNames is _coconut_recursive_func_0  #248 (line in Coconut source)
                    except _coconut.NameError:  #248 (line in Coconut source)
                        _coconut_tre_check_0 = False  #248 (line in Coconut source)
                    if _coconut_tre_check_0:  #248 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func(fakeEnvironment))  #248 (line in Coconut source)
                        continue  #248 (line in Coconut source)
                    else:  #248 (line in Coconut source)
                        return _coconut_tail_call_of(benchNames)(func(fakeEnvironment))  #248 (line in Coconut source)


            if not _coconut_match_check_1:  #249 (line in Coconut source)
                if _coconut_match_args_len == 1:  #249 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #249 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Bench):  #249 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Bench and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Bench, 'Bench', 2)  #249 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #249 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_9[0]  #249 (line in Coconut source)
                            if not _coconut_match_kwargs:  #249 (line in Coconut source)
                                _coconut_match_check_1 = True  #249 (line in Coconut source)
                if _coconut_match_check_1:  #249 (line in Coconut source)
                    name = _coconut_match_set_name_name  #249 (line in Coconut source)

                    return [name,]  #249 (line in Coconut source)

            if not _coconut_match_check_1:  #250 (line in Coconut source)
                if _coconut_match_args_len == 1:  #250 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #250 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, BenchGroup):  #250 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is BenchGroup and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, BenchGroup, 'BenchGroup', 2)  #250 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #250 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_11[0]  #250 (line in Coconut source)
                            _coconut_match_set_name_benchmarks = _coconut_match_temp_11[1]  #250 (line in Coconut source)
                            if not _coconut_match_kwargs:  #250 (line in Coconut source)
                                _coconut_match_check_1 = True  #250 (line in Coconut source)
                if _coconut_match_check_1:  #250 (line in Coconut source)
                    name = _coconut_match_set_name_name  #250 (line in Coconut source)
                    benchmarks = _coconut_match_set_name_benchmarks  #250 (line in Coconut source)

                    return [addPrefix(name, x) for b in benchmarks for x in benchNames(b)]  #251 (line in Coconut source)






            if _coconut_match_check_1 is False:  #242 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def benchNames', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)
            return None  #242 (line in Coconut source)

    _coconut_recursive_func_0 = benchNames  #242 (line in Coconut source)



@deriving(Read)  #258 (line in Coconut source)
class Measured(_coconut.typing.NamedTuple("Measured", [("measTime", 'float'), ("measCpuTime", 'float'), ("measCycles", 'Maybe[int]'), ("measIters", 'int'), ("measAllocated", 'Maybe[int]'), ("measPeakMbAllocated", 'Maybe[int]'), ("measNumGcs", 'Maybe[int]'), ("measBytesCopied", 'Maybe[int]'), ("measMutatorWallSeconds", 'Maybe[float]'), ("measMutatorCpuSeconds", 'Maybe[float]'), ("measGcWallSeconds", 'Maybe[float]'), ("measGcCpuSeconds", 'Maybe[float]')])):  #259 (line in Coconut source)
    """
    data Measured = Measured
      { measTime, measCpuTime :: Double, measCycles, measIters, measAllocated
      , measPeakMbAllocated, measNumGcs, measBytesCopied :: Int64
      , measMutatorWallSeconds, measMutatorCpuSeconds, measGcWallSeconds
      , measGcCpuSeconds :: Double }
    -- what running something measIters times took. What Python can't tell
    --  (cycles, and how much was allocated and copied) is Nothing, for which
    --  Haskell has special numbers
    """  #282 (line in Coconut source)

    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('measTime', 'measCpuTime', 'measCycles', 'measIters', 'measAllocated', 'measPeakMbAllocated', 'measNumGcs', 'measBytesCopied', 'measMutatorWallSeconds', 'measMutatorCpuSeconds', 'measGcWallSeconds', 'measGcCpuSeconds')  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        measTime: float  #259 (line in Coconut source)
        measCpuTime: float  #259 (line in Coconut source)
        measCycles: Maybe[int]  #259 (line in Coconut source)
        measIters: int  #259 (line in Coconut source)
        measAllocated: Maybe[int]  #259 (line in Coconut source)
        measPeakMbAllocated: Maybe[int]  #259 (line in Coconut source)
        measNumGcs: Maybe[int]  #259 (line in Coconut source)
        measBytesCopied: Maybe[int]  #259 (line in Coconut source)
        measMutatorWallSeconds: Maybe[float]  #259 (line in Coconut source)
        measMutatorCpuSeconds: Maybe[float]  #259 (line in Coconut source)
        measGcWallSeconds: Maybe[float]  #259 (line in Coconut source)
        measGcCpuSeconds: Maybe[float]  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (measTime, measCpuTime, measCycles, measIters, measAllocated, measPeakMbAllocated, measNumGcs, measBytesCopied, measMutatorWallSeconds, measMutatorCpuSeconds, measGcWallSeconds, measGcCpuSeconds,) = _coconut.data_field_getters(12)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)
    def __new__(cls,  #259 (line in Coconut source)
        measTime: float,  #260 (line in Coconut source)
        measCpuTime: float,  #261 (line in Coconut source)
        measCycles: Maybe[int],  #262 (line in Coconut source)
        measIters: int,  #263 (line in Coconut source)
        measAllocated: Maybe[int]=nothing,  #264 (line in Coconut source)
        measPeakMbAllocated: Maybe[int]=nothing,  #265 (line in Coconut source)
        measNumGcs: Maybe[int]=nothing,  #266 (line in Coconut source)
        measBytesCopied: Maybe[int]=nothing,  #267 (line in Coconut source)
        measMutatorWallSeconds: Maybe[float]=nothing,  #268 (line in Coconut source)
        measMutatorCpuSeconds: Maybe[float]=nothing,  #269 (line in Coconut source)
        measGcWallSeconds: Maybe[float]=nothing,  #270 (line in Coconut source)
        measGcCpuSeconds: Maybe[float]=nothing):  #271 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (measTime, measCpuTime, measCycles, measIters, measAllocated, measPeakMbAllocated, measNumGcs, measBytesCopied, measMutatorWallSeconds, measMutatorCpuSeconds, measGcWallSeconds, measGcCpuSeconds))  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1], 6: __new__.__defaults__[2], 7: __new__.__defaults__[3], 8: __new__.__defaults__[4], 9: __new__.__defaults__[5], 10: __new__.__defaults__[6], 11: __new__.__defaults__[7]}  #259 (line in Coconut source)
        _field_defaults = {"measAllocated": __new__.__defaults__[0], "measPeakMbAllocated": __new__.__defaults__[1], "measNumGcs": __new__.__defaults__[2], "measBytesCopied": __new__.__defaults__[3], "measMutatorWallSeconds": __new__.__defaults__[4], "measMutatorCpuSeconds": __new__.__defaults__[5], "measGcWallSeconds": __new__.__defaults__[6], "measGcCpuSeconds": __new__.__defaults__[7]}  #259 (line in Coconut source)

    @_coconut_tco  #284 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #284 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(self))  #284 (line in Coconut source)


    @staticmethod  #286 (line in Coconut source)
    @_coconut_tco  #287 (line in Coconut source)
    def __parseJSON__(value: T.Any) -> T.Any:  #287 (line in Coconut source)
        @_coconut_tco  #288 (line in Coconut source)
        def _coconut_lambda_0(fields: _Fields):  #288 (line in Coconut source)
            return _coconut_tail_call_of(Measured)(*fields)  #288 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_Fields": lambda: _Fields})  #288 (line in Coconut source)



        return _coconut_tail_call_of((fmap))(_coconut_lambda_0, parseJSON(_Fields, value))  #288 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('measTime', 'measCpuTime', 'measCycles', 'measIters', 'measAllocated', 'measPeakMbAllocated', 'measNumGcs', 'measBytesCopied', 'measMutatorWallSeconds', 'measMutatorCpuSeconds', 'measGcWallSeconds', 'measGcCpuSeconds'))  #288 (line in Coconut source)

if TYPE_CHECKING:  #291 (line in Coconut source)
    _Fields = _coconut.TypeAliasType("_Fields", '(_coconut.typing.Tuple[float, float, Maybe[int], int, Maybe[int], Maybe[int], Maybe[int], Maybe[int], Maybe[float], Maybe[float], Maybe[float], Maybe[float]])')  # type: _coconut.typing.TypeAlias  #291 (line in Coconut source)
else:  #291 (line in Coconut source)
    _Fields = _coconut_type_alias('_Fields', '(_coconut.typing.Tuple[float, float, Maybe[int], int, Maybe[int], Maybe[int], Maybe[int], Maybe[int], Maybe[float], Maybe[float], Maybe[float], Maybe[float]])', _coconut.globals())  #291 (line in Coconut source)



#: measureAccessors_ :: [(String, (Measured -> Maybe Double, String))]
measureAccessors_: _coconut.typing.Sequence[((_coconut.typing.Tuple[str, (_coconut.typing.Tuple[_coconut.typing.Callable[[Measured], Maybe[float]], str])]))] = [  #298 (line in Coconut source)
    ("time", (_coconut_base_compose((((lambda _coconut_obj: _coconut_obj.measTime) if TYPE_CHECKING else _coconut.operator.attrgetter("measTime"))), (Just, 0, False)), "wall-clock time")),  #299 (line in Coconut source)
    ("cpuTime", (_coconut_base_compose((((lambda _coconut_obj: _coconut_obj.measCpuTime) if TYPE_CHECKING else _coconut.operator.attrgetter("measCpuTime"))), (Just, 0, False)), "CPU time")),  #300 (line in Coconut source)
    ("cycles", ((((lambda _coconut_obj: _coconut_obj.measCycles) if TYPE_CHECKING else _coconut.operator.attrgetter("measCycles"))), "CPU cycles")),  #301 (line in Coconut source)
    ("iters", (_coconut_base_compose((((lambda _coconut_obj: _coconut_obj.measIters) if TYPE_CHECKING else _coconut.operator.attrgetter("measIters"))), (float, 0, False), (Just, 0, False)), "loop iterations")),  #302 (line in Coconut source)
    ("allocated", ((((lambda _coconut_obj: _coconut_obj.measAllocated) if TYPE_CHECKING else _coconut.operator.attrgetter("measAllocated"))), "bytes allocated")),  #303 (line in Coconut source)
    ("peakMbAllocated", ((((lambda _coconut_obj: _coconut_obj.measPeakMbAllocated) if TYPE_CHECKING else _coconut.operator.attrgetter("measPeakMbAllocated"))), "peak megabytes allocated")),  #304 (line in Coconut source)
    ("numGcs", ((((lambda _coconut_obj: _coconut_obj.measNumGcs) if TYPE_CHECKING else _coconut.operator.attrgetter("measNumGcs"))), "number of garbage collections")),  #305 (line in Coconut source)
    ("bytesCopied", ((((lambda _coconut_obj: _coconut_obj.measBytesCopied) if TYPE_CHECKING else _coconut.operator.attrgetter("measBytesCopied"))), "number of bytes copied during GC")),  #306 (line in Coconut source)
    ("mutatorWallSeconds", ((((lambda _coconut_obj: _coconut_obj.measMutatorWallSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measMutatorWallSeconds"))), "wall-clock time outside of GC")),  #307 (line in Coconut source)
    ("mutatorCpuSeconds", ((((lambda _coconut_obj: _coconut_obj.measMutatorCpuSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measMutatorCpuSeconds"))), "CPU time spent outside of GC")),  #308 (line in Coconut source)
    ("gcWallSeconds", ((((lambda _coconut_obj: _coconut_obj.measGcWallSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measGcWallSeconds"))), "wall-clock time spent doing GC")),  #309 (line in Coconut source)
    ("gcCpuSeconds", ((((lambda _coconut_obj: _coconut_obj.measGcCpuSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measGcCpuSeconds"))), "CPU time spent doing GC"))]  #310 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)

#: measureKeys :: [String]
#: -- the names of what's measured
measureKeys: T.List[str] = [name for name, _ in measureAccessors_]  #315 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)

#: measureAccessors :: Map String (Measured -> Maybe Double, String)
#: -- how to get each of them, and what it is
measureAccessors: T.Mapping[str, (_coconut.typing.Tuple[_coconut.typing.Callable[[Measured], Maybe[float]], str])] = frozendict(  #319 (line in Coconut source)
    measureAccessors_)  #320 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #319 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def rescale(m: Measured) -> Measured:  #324 (line in Coconut source)
    """
    rescale :: Measured -> Measured
    -- for one iteration, except for measIters, measAllocated, and
    --  measPeakMbAllocated
    """  #329 (line in Coconut source)
    _coconut_where_n_0 = m.measIters  #341 (line in Coconut source)
    def _coconut_where_whole_0(x: int) -> int:  #342 (line in Coconut source)
        return round(x / _coconut_where_n_0)  #342 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_whole_0, None, lambda: {"int": lambda: int})  #342 (line in Coconut source)


    return _coconut_tail_call_of(m._replace)(  #330 (line in Coconut source)
        measTime=m.measTime / _coconut_where_n_0,  #331 (line in Coconut source)
        measCpuTime=m.measCpuTime / _coconut_where_n_0,  #332 (line in Coconut source)
        measCycles=fmap(_coconut_where_whole_0, m.measCycles),  #333 (line in Coconut source)
        measNumGcs=fmap(_coconut_where_whole_0, m.measNumGcs),  #334 (line in Coconut source)
        measBytesCopied=fmap(_coconut_where_whole_0, m.measBytesCopied),  #335 (line in Coconut source)
        measMutatorWallSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measMutatorWallSeconds),  #336 (line in Coconut source)
        measMutatorCpuSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measMutatorCpuSeconds),  #337 (line in Coconut source)
        measGcWallSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measGcWallSeconds),  #338 (line in Coconut source)
        measGcCpuSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measGcCpuSeconds))  #339 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rescale)  #324 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def measure(func: _coconut.typing.Callable[[Measured], _coconut_typevar_A_10], measured: _coconut.typing.Iterable[Measured]) -> Vector[_coconut_typevar_A_10]:  #345 (line in Coconut source)
    """
    measure :: Unbox a => (Measured -> a) -> Vector Measured -> Vector a
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(map(func, measured))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measure)  #345 (line in Coconut source)


__all__ = [  #352 (line in Coconut source)
    "Benchmarkable",  #353 (line in Coconut source)
    "toBenchmarkable",  #354 (line in Coconut source)
    "whnf",  #355 (line in Coconut source)
    "nf",  #356 (line in Coconut source)
    "whnfIO",  #357 (line in Coconut source)
    "nfIO",  #358 (line in Coconut source)
    "whnfAppIO",  #359 (line in Coconut source)
    "nfAppIO",  #360 (line in Coconut source)
    "perBatchEnvWithCleanup",  #361 (line in Coconut source)
    "perBatchEnv",  #362 (line in Coconut source)
    "perRunEnvWithCleanup",  #363 (line in Coconut source)
    "perRunEnv",  #364 (line in Coconut source)
    "FakeEnvironment",  #365 (line in Coconut source)
    "fakeEnvironment",  #366 (line in Coconut source)
    "Benchmark",  #367 (line in Coconut source)
    "bench",  #368 (line in Coconut source)
    "bgroup",  #369 (line in Coconut source)
    "envWithCleanup",  #370 (line in Coconut source)
    "env",  #371 (line in Coconut source)
    "addPrefix",  #372 (line in Coconut source)
    "benchNames",  #373 (line in Coconut source)
    "Measured",  #374 (line in Coconut source)
    "measureAccessors_",  #375 (line in Coconut source)
    "measureKeys",  #376 (line in Coconut source)
    "measureAccessors",  #377 (line in Coconut source)
    "rescale",  #378 (line in Coconut source)
    "measure",  #379 (line in Coconut source)
    "Environment",  #380 (line in Coconut source)
    "Bench",  #381 (line in Coconut source)
    "BenchGroup"]  #382 (line in Coconut source)
