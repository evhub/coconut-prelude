#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xffeb2ae9

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Criterion/Measurement/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.Measurement.Types: benchmarks, and what's measured of them (from the
criterion-measurement package).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.DeepSeq import rnf  #12 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #13 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #14 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #14 (line in Coconut source)
from prelude.Data.Vector import Vector  #15 (line in Coconut source)
from prelude.Data.Vector import fromList  #15 (line in Coconut source)
from prelude.util import deriving  #16 (line in Coconut source)


# Benchmarks:


class Benchmarkable(_coconut.typing.NamedTuple("Benchmarkable", [("allocEnv", '_coconut.typing.Callable[[int], IO[T.Any]]'), ("cleanEnv", '_coconut.typing.Callable[[int, T.Any], IO[T.Any]]'), ("runRepeatedly", '_coconut.typing.Callable[[T.Any, int], IO[T.Any]]'), ("perRun", 'bool')])):  #22 (line in Coconut source)
    """
    data Benchmarkable = forall a. NFData a => Benchmarkable
      { allocEnv :: Int64 -> IO a, cleanEnv :: Int64 -> a -> IO ()
      , runRepeatedly :: a -> Int64 -> IO (), perRun :: Bool }
    -- something to run a number of times. Make one with nf, whnf, nfIO, ...
    """  #31 (line in Coconut source)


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
        allocEnv: _coconut.typing.Callable[[int], IO[T.Any]], cleanEnv: _coconut.typing.Callable[[int, T.Any], IO[T.Any]],  #23 (line in Coconut source)
        runRepeatedly: _coconut.typing.Callable[[T.Any, int], IO[T.Any]], perRun: bool=False):  #24 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (allocEnv, cleanEnv, runRepeatedly, perRun))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #22 (line in Coconut source)
        _field_defaults = {"perRun": __new__.__defaults__[0]}  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('allocEnv', 'cleanEnv', 'runRepeatedly', 'perRun'))  #22 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def _nothing_to_do(*_: T.Any) -> IO[Unit]:  #34 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_to_do)  #34 (line in Coconut source)


def toBenchmarkable(run: _coconut.typing.Callable[[int], IO[T.Any]]) -> Benchmarkable:  #37 (line in Coconut source)
    """
    toBenchmarkable :: (Int64 -> IO ()) -> Benchmarkable
    -- run(n) has to do it n times
    """  #41 (line in Coconut source)
    return Benchmarkable(_nothing_to_do, _nothing_to_do, lambda _, n: run(n))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBenchmarkable)  #37 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def whnf(func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], x: _coconut_typevar_A_0) -> Benchmarkable:  #45 (line in Coconut source)
    """
    whnf :: (a -> b) -> a -> Benchmarkable
    -- func(x), which might return something lazy
    """  #49 (line in Coconut source)
# (map and repeat call it without any of the interpreter's steps in between)
    return _coconut_tail_call_of(toBenchmarkable)(lambda n: IO(lambda: consume(map(func, _it.repeat(x, n)))))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnf)  #45 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def nf(func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], x: _coconut_typevar_A_1) -> Benchmarkable:  #54 (line in Coconut source)
    """
    nf :: NFData b => (a -> b) -> a -> Benchmarkable
    -- func(x), and evaluating all of what it returns (see Control.DeepSeq)
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(whnf)(_coconut_base_compose(func, (rnf, 0, False)), x)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nf)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def whnfIO(io: IO[T.Any]) -> Benchmarkable:  #62 (line in Coconut source)
    """
    whnfIO :: IO a -> Benchmarkable
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(toBenchmarkable)(lambda n: replicateM_(n, io))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnfIO)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def nfIO(io: IO[T.Any]) -> Benchmarkable:  #69 (line in Coconut source)
    """
    nfIO :: NFData a => IO a -> Benchmarkable
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(whnfIO)((fmap)(rnf, io))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfIO)  #69 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def whnfAppIO(func: _coconut.typing.Callable[[_coconut_typevar_A_2], IO[T.Any]], x: _coconut_typevar_A_2) -> Benchmarkable:  #76 (line in Coconut source)
    """
    whnfAppIO :: (a -> IO b) -> a -> Benchmarkable
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(whnfIO)((bind)(IO.__pure__(x), func))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnfAppIO)  #76 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def nfAppIO(func: _coconut.typing.Callable[[_coconut_typevar_A_3], IO[T.Any]], x: _coconut_typevar_A_3) -> Benchmarkable:  #83 (line in Coconut source)
    """
    nfAppIO :: NFData b => (a -> IO b) -> a -> Benchmarkable
    -- nfIO(func(x)), calling func each time
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(nfIO)((bind)(IO.__pure__(x), func))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfAppIO)  #83 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #91 (line in Coconut source)

def perBatchEnvWithCleanup(  #91 (line in Coconut source)
    alloc: _coconut.typing.Callable[[int], IO[_coconut_typevar_A_4]], clean: _coconut.typing.Callable[[int, _coconut_typevar_A_4], IO[T.Any]], work: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[T.Any]]  #92 (line in Coconut source)
    ) -> Benchmarkable:  #93 (line in Coconut source)
    """
    perBatchEnvWithCleanup :: (NFData env, NFData b)
      => (Int64 -> IO env) -> (Int64 -> env -> IO ()) -> (env -> IO b) -> Benchmarkable
    """  #97 (line in Coconut source)
    return Benchmarkable(alloc, clean, lambda x, n: replicateM_(n, (fmap)(rnf, work(x))))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perBatchEnvWithCleanup)  #91 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def perBatchEnv(alloc: _coconut.typing.Callable[[int], IO[_coconut_typevar_A_5]], work: _coconut.typing.Callable[[_coconut_typevar_A_5], IO[T.Any]]) -> Benchmarkable:  #101 (line in Coconut source)
    """
    perBatchEnv :: (NFData env, NFData b) => (Int64 -> IO env) -> (env -> IO b) -> Benchmarkable
    -- something that uses up what alloc makes for a number of runs, whose
    --  time isn't counted:
    --  perBatchEnv(n => newQueue(range(n)), queue => pop(queue))
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(perBatchEnvWithCleanup)(alloc, _nothing_to_do, work)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perBatchEnv)  #101 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def perRunEnvWithCleanup(alloc: IO[_coconut_typevar_A_6], clean: _coconut.typing.Callable[[_coconut_typevar_A_6], IO[T.Any]], work: _coconut.typing.Callable[[_coconut_typevar_A_6], IO[T.Any]]) -> Benchmarkable:  #111 (line in Coconut source)
    """
    perRunEnvWithCleanup :: (NFData env, NFData b)
      => IO env -> (env -> IO ()) -> (env -> IO b) -> Benchmarkable
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(perBatchEnvWithCleanup(lambda _: alloc, lambda _, x: clean(x), work)._replace)(perRun=True)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perRunEnvWithCleanup)  #111 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def perRunEnv(alloc: IO[_coconut_typevar_A_7], work: _coconut.typing.Callable[[_coconut_typevar_A_7], IO[T.Any]]) -> Benchmarkable:  #119 (line in Coconut source)
    """
    perRunEnv :: (NFData env, NFData b) => IO env -> (env -> IO b) -> Benchmarkable
    -- something that uses up what alloc makes each time. Only for what takes
    --  much longer than looking at the clock:
    --  perRunEnv(shuffled(10**5), xs => sort(xs))
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(perRunEnvWithCleanup)(alloc, _nothing_to_do, work)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perRunEnv)  #119 (line in Coconut source)


class FakeEnvironment():  #129 (line in Coconut source)
    """
    What the function given to env gets while only the benchmarks' names are
    looked for: its attributes, items, and results are all the same.
    """  #133 (line in Coconut source)

    def __getattr__(self, name: str) -> FakeEnvironment:  #135 (line in Coconut source)
        if name.startswith("__") and name.endswith("__"):  #136 (line in Coconut source)
            raise AttributeError(name)  #137 (line in Coconut source)
        return self  #138 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> FakeEnvironment:  #140 (line in Coconut source)
        return self  #140 (line in Coconut source)


    def __call__(self, *_: T.Any, **_kwargs: T.Any) -> FakeEnvironment:  #142 (line in Coconut source)
        return self  #142 (line in Coconut source)


    def __iter__(self) -> T.Any:  #144 (line in Coconut source)
        raise TypeError(  #145 (line in Coconut source)
            "an environment isn't there yet when its benchmarks are listed, so it can't be taken apart: get its parts"  #146 (line in Coconut source)
            + " where they're used, with e[0] or e.name")  #147 (line in Coconut source)


    def __repr__(self) -> str:  #150 (line in Coconut source)
        return "Criterion attempted to retrieve a non-existent environment!"  #150 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #150 (line in Coconut source)

fakeEnvironment: T.Any = FakeEnvironment()  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)


class _coconut_union_Benchmark(_coconut.union_base):  #156 (line in Coconut source)
    """
    data Benchmark where
      Environment :: NFData env => IO env -> (env -> IO a) -> (env -> Benchmark) -> Benchmark
      Benchmark :: String -> Benchmarkable -> Benchmark
      BenchGroup :: String -> [Benchmark] -> Benchmark
    -- one or more of them (whose second kind is called Bench here)
    """  #163 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    if TYPE_CHECKING:  #156 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Environment], _coconut.typing.Type[Bench], _coconut.typing.Type[BenchGroup]], ...]]'  #156 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Benchmark]]'  #156 (line in Coconut source)
    else:  #156 (line in Coconut source)
        _coconut_union_variants = ('Environment', 'Bench', 'BenchGroup')  #156 (line in Coconut source)

    if TYPE_CHECKING:  #169 (line in Coconut source)
        def __show__(self: Benchmark) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #169 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #169 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: Benchmark) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #169 (line in Coconut source)
            if _coconut.isinstance(self, Environment) or _coconut.isinstance(self, Bench) or _coconut.isinstance(self, BenchGroup):  #169 (line in Coconut source)
                pass  #169 (line in Coconut source)
            else:  #169 (line in Coconut source)
                _coconut.match_must_be_total(self)  #169 (line in Coconut source)

    else:  #169 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #169 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #169 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #169 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #169 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
            if not _coconut_match_check_0:  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #171 (line in Coconut source)
                    func = _coconut_sentinel  #171 (line in Coconut source)
                if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #171 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Environment):  #171 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Environment and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Environment, 'Environment', 3)  #171 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #171 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_1[2]  #171 (line in Coconut source)
                            if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                _coconut_match_check_0 = True  #171 (line in Coconut source)
                if _coconut_match_check_0:  #171 (line in Coconut source)
                    func = _coconut_match_set_name_func  #171 (line in Coconut source)

                    return "Environment _ _" + func(fakeEnvironment).__show__()  #171 (line in Coconut source)

            if not _coconut_match_check_0:  #172 (line in Coconut source)
                if TYPE_CHECKING:  #172 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #172 (line in Coconut source)
                    name = _coconut_sentinel  #172 (line in Coconut source)
                if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #172 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Bench):  #172 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Bench and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Bench, 'Bench', 2)  #172 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #172 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_3[0]  #172 (line in Coconut source)
                            if not _coconut_match_kwargs:  #172 (line in Coconut source)
                                _coconut_match_check_0 = True  #172 (line in Coconut source)
                if _coconut_match_check_0:  #172 (line in Coconut source)
                    name = _coconut_match_set_name_name  #172 (line in Coconut source)

                    return f'Benchmark "{name}"'  #172 (line in Coconut source)

            if not _coconut_match_check_0:  #173 (line in Coconut source)
                if TYPE_CHECKING:  #173 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #173 (line in Coconut source)
                    name = _coconut_sentinel  #173 (line in Coconut source)
                if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #173 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, BenchGroup):  #173 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is BenchGroup and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, BenchGroup, 'BenchGroup', 2)  #173 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #173 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #173 (line in Coconut source)
                            if not _coconut_match_kwargs:  #173 (line in Coconut source)
                                _coconut_match_check_0 = True  #173 (line in Coconut source)
                if _coconut_match_check_0:  #173 (line in Coconut source)
                    name = _coconut_match_set_name_name  #173 (line in Coconut source)

                    return f'BenchGroup "{name}"'  #173 (line in Coconut source)



            if _coconut_match_check_0 is False:  #169 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__:', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #156 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Benchmark'))(_coconut_union_Benchmark)  #156 (line in Coconut source)
class Environment(_coconut_union_Benchmark, _coconut.typing.NamedTuple("Environment", [("setup", 'IO[T.Any]'), ("cleanup", '_coconut.typing.Callable[[T.Any], IO[T.Any]]'), ("func", '_coconut.typing.Callable[[T.Any], Benchmark]')]), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('setup', 'cleanup', 'func')  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        setup: IO[T.Any]  #164 (line in Coconut source)
        cleanup: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #164 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], Benchmark]  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (setup, cleanup, func,) = _coconut.data_field_getters(3)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('setup', 'cleanup', 'func'))  #164 (line in Coconut source)
class Bench(_coconut_union_Benchmark, _coconut.typing.NamedTuple("Bench", [("name", 'str'), ("run", 'Benchmarkable')]), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('name', 'run')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        name: str  #165 (line in Coconut source)
        run: Benchmarkable  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, run,) = _coconut.data_field_getters(2)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'run'))  #165 (line in Coconut source)
class BenchGroup(_coconut_union_Benchmark, _coconut.typing.NamedTuple("BenchGroup", [("name", 'str'), ("benchmarks", 'T.Tuple[Benchmark, ...]')]), _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('name', 'benchmarks')  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        name: str  #166 (line in Coconut source)
        benchmarks: T.Tuple[Benchmark, ...]  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, benchmarks,) = _coconut.data_field_getters(2)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'benchmarks'))  #166 (line in Coconut source)

if TYPE_CHECKING:  #156 (line in Coconut source)
    Benchmark = Environment | Bench | BenchGroup  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    _coconut_union_Benchmark.__union_variants__ = (Environment, Bench, BenchGroup)  #156 (line in Coconut source)
    _coconut_union_Benchmark.__union__ = _coconut_union_Benchmark  #156 (line in Coconut source)
    Benchmark = _coconut_union_Benchmark  #156 (line in Coconut source)

def bench(name: str, run: Benchmarkable) -> Benchmark:  #176 (line in Coconut source)
    """
    bench :: String -> Benchmarkable -> Benchmark
    """  #179 (line in Coconut source)
    return Bench(name, run)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bench)  #176 (line in Coconut source)


def bgroup(name: str, benchmarks: _coconut.typing.Iterable[Benchmark]) -> Benchmark:  #183 (line in Coconut source)
    """
    bgroup :: String -> [Benchmark] -> Benchmark
    """  #186 (line in Coconut source)
    return BenchGroup(name, tuple(benchmarks))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgroup)  #183 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #190 (line in Coconut source)

def envWithCleanup(setup: IO[_coconut_typevar_A_8], cleanup: _coconut.typing.Callable[[_coconut_typevar_A_8], IO[T.Any]], func: _coconut.typing.Callable[[_coconut_typevar_A_8], Benchmark]) -> Benchmark:  #190 (line in Coconut source)
    """
    envWithCleanup :: NFData env => IO env -> (env -> IO a) -> (env -> Benchmark) -> Benchmark
    """  #193 (line in Coconut source)
    return Environment(setup, cleanup, func)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envWithCleanup)  #190 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def env(setup: IO[_coconut_typevar_A_9], func: _coconut.typing.Callable[[_coconut_typevar_A_9], Benchmark]) -> Benchmark:  #197 (line in Coconut source)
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
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(envWithCleanup)(setup, _nothing_to_do, func)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(env)  #197 (line in Coconut source)


def addPrefix(prefix: str, name: str) -> str:  #215 (line in Coconut source)
    """
    addPrefix :: String -> String -> String
    """  #218 (line in Coconut source)
    return f"{prefix}/{name}" if prefix else name  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPrefix)  #215 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def benchNames(benchmark: Benchmark) -> T.List[str]:  #222 (line in Coconut source)
        """
    benchNames :: Benchmark -> [String]
    -- with their groups' names: ["fib/10", "fib/20"]
    """  #222 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #222 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(benchmark: Benchmark) -> None:  #222 (line in Coconut source)
        if _coconut.isinstance(benchmark, Environment) or _coconut.isinstance(benchmark, Bench) or _coconut.isinstance(benchmark, BenchGroup):  #222 (line in Coconut source)
            pass  #222 (line in Coconut source)
        else:  #222 (line in Coconut source)
            _coconut.match_must_be_total(benchmark)  #222 (line in Coconut source)

else:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    @_coconut_match_params('1 benchmark', {"benchmark": 'Benchmark', "return": 'T.List[str]'})  #226 (line in Coconut source)
    def benchNames(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
        """
    benchNames :: Benchmark -> [String]
    -- with their groups' names: ["fib/10", "fib/20"]
    """  #222 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #222 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #222 (line in Coconut source)
        while True:  #222 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #222 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #222 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
            if not _coconut_match_check_1:  #228 (line in Coconut source)
                if TYPE_CHECKING:  #228 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #228 (line in Coconut source)
                    func = _coconut_sentinel  #228 (line in Coconut source)
                if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #228 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Environment):  #228 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Environment and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, Environment, 'Environment', 3)  #228 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #228 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_7[2]  #228 (line in Coconut source)
                            if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                _coconut_match_check_1 = True  #228 (line in Coconut source)
                if _coconut_match_check_1:  #228 (line in Coconut source)
                    func = _coconut_match_set_name_func  #228 (line in Coconut source)

                    try:  #228 (line in Coconut source)
                        _coconut_tre_check_0 = benchNames is _coconut_recursive_func_0  #228 (line in Coconut source)
                    except _coconut.NameError:  #228 (line in Coconut source)
                        _coconut_tre_check_0 = False  #228 (line in Coconut source)
                    if _coconut_tre_check_0:  #228 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func(fakeEnvironment))  #228 (line in Coconut source)
                        continue  #228 (line in Coconut source)
                    else:  #228 (line in Coconut source)
                        return _coconut_tail_call_of(benchNames)(func(fakeEnvironment))  #228 (line in Coconut source)


            if not _coconut_match_check_1:  #229 (line in Coconut source)
                if TYPE_CHECKING:  #229 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #229 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #229 (line in Coconut source)
                    name = _coconut_sentinel  #229 (line in Coconut source)
                if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #229 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Bench):  #229 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Bench and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Bench, 'Bench', 2)  #229 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #229 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_9[0]  #229 (line in Coconut source)
                            if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                _coconut_match_check_1 = True  #229 (line in Coconut source)
                if _coconut_match_check_1:  #229 (line in Coconut source)
                    name = _coconut_match_set_name_name  #229 (line in Coconut source)

                    return [name,]  #229 (line in Coconut source)

            if not _coconut_match_check_1:  #230 (line in Coconut source)
                if TYPE_CHECKING:  #230 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #230 (line in Coconut source)
                    _coconut_match_set_name_benchmarks = _coconut_sentinel  #230 (line in Coconut source)
                    name = _coconut_sentinel  #230 (line in Coconut source)
                    benchmarks = _coconut_sentinel  #230 (line in Coconut source)
                if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #230 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, BenchGroup):  #230 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is BenchGroup and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, BenchGroup, 'BenchGroup', 2)  #230 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #230 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_11[0]  #230 (line in Coconut source)
                            _coconut_match_set_name_benchmarks = _coconut_match_temp_11[1]  #230 (line in Coconut source)
                            if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                _coconut_match_check_1 = True  #230 (line in Coconut source)
                if _coconut_match_check_1:  #230 (line in Coconut source)
                    name = _coconut_match_set_name_name  #230 (line in Coconut source)
                    benchmarks = _coconut_match_set_name_benchmarks  #230 (line in Coconut source)

                    return [addPrefix(name, x) for b in benchmarks for x in benchNames(b)]  #230 (line in Coconut source)


# Measurements:



            if _coconut_match_check_1 is False:  #222 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def benchNames:', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)
            return None  #222 (line in Coconut source)

    _coconut_recursive_func_0 = benchNames  #222 (line in Coconut source)



class Measured(_coconut.typing.NamedTuple("Measured", [("measTime", 'float'), ("measCpuTime", 'float'), ("measCycles", 'Maybe[int]'), ("measIters", 'int'), ("measAllocated", 'Maybe[int]'), ("measPeakMbAllocated", 'Maybe[int]'), ("measNumGcs", 'Maybe[int]'), ("measBytesCopied", 'Maybe[int]'), ("measMutatorWallSeconds", 'Maybe[float]'), ("measMutatorCpuSeconds", 'Maybe[float]'), ("measGcWallSeconds", 'Maybe[float]'), ("measGcCpuSeconds", 'Maybe[float]')])):  #236 (line in Coconut source)
    """
    data Measured = Measured
      { measTime, measCpuTime :: Double, measCycles, measIters, measAllocated
      , measPeakMbAllocated, measNumGcs, measBytesCopied :: Int64
      , measMutatorWallSeconds, measMutatorCpuSeconds, measGcWallSeconds
      , measGcCpuSeconds :: Double }
    -- what running something measIters times took. What Python can't tell
    --  (cycles, and how much was allocated and copied) is Nothing, for which
    --  Haskell has special numbers
    """  #259 (line in Coconut source)

    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ('measTime', 'measCpuTime', 'measCycles', 'measIters', 'measAllocated', 'measPeakMbAllocated', 'measNumGcs', 'measBytesCopied', 'measMutatorWallSeconds', 'measMutatorCpuSeconds', 'measGcWallSeconds', 'measGcCpuSeconds')  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        measTime: float  #236 (line in Coconut source)
        measCpuTime: float  #236 (line in Coconut source)
        measCycles: Maybe[int]  #236 (line in Coconut source)
        measIters: int  #236 (line in Coconut source)
        measAllocated: Maybe[int]  #236 (line in Coconut source)
        measPeakMbAllocated: Maybe[int]  #236 (line in Coconut source)
        measNumGcs: Maybe[int]  #236 (line in Coconut source)
        measBytesCopied: Maybe[int]  #236 (line in Coconut source)
        measMutatorWallSeconds: Maybe[float]  #236 (line in Coconut source)
        measMutatorCpuSeconds: Maybe[float]  #236 (line in Coconut source)
        measGcWallSeconds: Maybe[float]  #236 (line in Coconut source)
        measGcCpuSeconds: Maybe[float]  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (measTime, measCpuTime, measCycles, measIters, measAllocated, measPeakMbAllocated, measNumGcs, measBytesCopied, measMutatorWallSeconds, measMutatorCpuSeconds, measGcWallSeconds, measGcCpuSeconds,) = _coconut.data_field_getters(12)  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)
    def __new__(cls,  #236 (line in Coconut source)
        measTime: float,  #237 (line in Coconut source)
        measCpuTime: float,  #238 (line in Coconut source)
        measCycles: Maybe[int],  #239 (line in Coconut source)
        measIters: int,  #240 (line in Coconut source)
        measAllocated: Maybe[int]=nothing,  #241 (line in Coconut source)
        measPeakMbAllocated: Maybe[int]=nothing,  #242 (line in Coconut source)
        measNumGcs: Maybe[int]=nothing,  #243 (line in Coconut source)
        measBytesCopied: Maybe[int]=nothing,  #244 (line in Coconut source)
        measMutatorWallSeconds: Maybe[float]=nothing,  #245 (line in Coconut source)
        measMutatorCpuSeconds: Maybe[float]=nothing,  #246 (line in Coconut source)
        measGcWallSeconds: Maybe[float]=nothing,  #247 (line in Coconut source)
        measGcCpuSeconds: Maybe[float]=nothing):  #248 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (measTime, measCpuTime, measCycles, measIters, measAllocated, measPeakMbAllocated, measNumGcs, measBytesCopied, measMutatorWallSeconds, measMutatorCpuSeconds, measGcWallSeconds, measGcCpuSeconds))  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1], 6: __new__.__defaults__[2], 7: __new__.__defaults__[3], 8: __new__.__defaults__[4], 9: __new__.__defaults__[5], 10: __new__.__defaults__[6], 11: __new__.__defaults__[7]}  #236 (line in Coconut source)
        _field_defaults = {"measAllocated": __new__.__defaults__[0], "measPeakMbAllocated": __new__.__defaults__[1], "measNumGcs": __new__.__defaults__[2], "measBytesCopied": __new__.__defaults__[3], "measMutatorWallSeconds": __new__.__defaults__[4], "measMutatorCpuSeconds": __new__.__defaults__[5], "measGcWallSeconds": __new__.__defaults__[6], "measGcCpuSeconds": __new__.__defaults__[7]}  #236 (line in Coconut source)

    @_coconut_tco  #261 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #261 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(self))  #261 (line in Coconut source)


    @staticmethod  #263 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def __parseJSON__(value: T.Any) -> T.Any:  #264 (line in Coconut source)
        def _coconut_lambda_0(fields: _Fields):  #265 (line in Coconut source)
            return Measured(*fields)  #265 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_Fields": lambda: _Fields})  #265 (line in Coconut source)



        return _coconut_tail_call_of((fmap))(_coconut_lambda_0, parseJSON(_Fields, value))  #265 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('measTime', 'measCpuTime', 'measCycles', 'measIters', 'measAllocated', 'measPeakMbAllocated', 'measNumGcs', 'measBytesCopied', 'measMutatorWallSeconds', 'measMutatorCpuSeconds', 'measGcWallSeconds', 'measGcCpuSeconds'))  #265 (line in Coconut source)

if TYPE_CHECKING:  #268 (line in Coconut source)
    _Fields = _coconut.TypeAliasType("_Fields", '(_coconut.typing.Tuple[float, float, Maybe[int], int, Maybe[int], Maybe[int], Maybe[int], Maybe[int], Maybe[float], Maybe[float], Maybe[float], Maybe[float]])')  # type: _coconut.typing.TypeAlias  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    _Fields = _coconut_type_alias('_Fields', '(_coconut.typing.Tuple[float, float, Maybe[int], int, Maybe[int], Maybe[int], Maybe[int], Maybe[int], Maybe[float], Maybe[float], Maybe[float], Maybe[float]])', _coconut.globals())  #268 (line in Coconut source)


deriving("Read")(Measured)  #273 (line in Coconut source)


#: measureAccessors_ :: [(String, (Measured -> Maybe Double, String))]
measureAccessors_: _coconut.typing.Sequence[((_coconut.typing.Tuple[str, (_coconut.typing.Tuple[_coconut.typing.Callable[[Measured], Maybe[float]], str])]))] = [  #277 (line in Coconut source)
    ("time", (_coconut_base_compose((((lambda _coconut_obj: _coconut_obj.measTime) if TYPE_CHECKING else _coconut.operator.attrgetter("measTime"))), (Just, 0, False)), "wall-clock time")),  #278 (line in Coconut source)
    ("cpuTime", (_coconut_base_compose((((lambda _coconut_obj: _coconut_obj.measCpuTime) if TYPE_CHECKING else _coconut.operator.attrgetter("measCpuTime"))), (Just, 0, False)), "CPU time")),  #279 (line in Coconut source)
    ("cycles", ((((lambda _coconut_obj: _coconut_obj.measCycles) if TYPE_CHECKING else _coconut.operator.attrgetter("measCycles"))), "CPU cycles")),  #280 (line in Coconut source)
    ("iters", (_coconut_base_compose((((lambda _coconut_obj: _coconut_obj.measIters) if TYPE_CHECKING else _coconut.operator.attrgetter("measIters"))), (float, 0, False), (Just, 0, False)), "loop iterations")),  #281 (line in Coconut source)
    ("allocated", ((((lambda _coconut_obj: _coconut_obj.measAllocated) if TYPE_CHECKING else _coconut.operator.attrgetter("measAllocated"))), "bytes allocated")),  #282 (line in Coconut source)
    ("peakMbAllocated", ((((lambda _coconut_obj: _coconut_obj.measPeakMbAllocated) if TYPE_CHECKING else _coconut.operator.attrgetter("measPeakMbAllocated"))), "peak megabytes allocated")),  #283 (line in Coconut source)
    ("numGcs", ((((lambda _coconut_obj: _coconut_obj.measNumGcs) if TYPE_CHECKING else _coconut.operator.attrgetter("measNumGcs"))), "number of garbage collections")),  #284 (line in Coconut source)
    ("bytesCopied", ((((lambda _coconut_obj: _coconut_obj.measBytesCopied) if TYPE_CHECKING else _coconut.operator.attrgetter("measBytesCopied"))), "number of bytes copied during GC")),  #285 (line in Coconut source)
    ("mutatorWallSeconds", ((((lambda _coconut_obj: _coconut_obj.measMutatorWallSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measMutatorWallSeconds"))), "wall-clock time outside of GC")),  #286 (line in Coconut source)
    ("mutatorCpuSeconds", ((((lambda _coconut_obj: _coconut_obj.measMutatorCpuSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measMutatorCpuSeconds"))), "CPU time spent outside of GC")),  #287 (line in Coconut source)
    ("gcWallSeconds", ((((lambda _coconut_obj: _coconut_obj.measGcWallSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measGcWallSeconds"))), "wall-clock time spent doing GC")),  #288 (line in Coconut source)
    ("gcCpuSeconds", ((((lambda _coconut_obj: _coconut_obj.measGcCpuSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measGcCpuSeconds"))), "CPU time spent doing GC"))]  #289 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)

#: measureKeys :: [String]
#: -- the names of what's measured
measureKeys: T.List[str] = [name for name, _ in measureAccessors_]  #294 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #294 (line in Coconut source)

#: measureAccessors :: Map String (Measured -> Maybe Double, String)
#: -- how to get each of them, and what it is
measureAccessors: T.Mapping[str, (_coconut.typing.Tuple[_coconut.typing.Callable[[Measured], Maybe[float]], str])] = frozendict(measureAccessors_)  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def rescale(m: Measured) -> Measured:  #301 (line in Coconut source)
    """
    rescale :: Measured -> Measured
    -- for one iteration, except for measIters, measAllocated, and
    --  measPeakMbAllocated
    """  #306 (line in Coconut source)
    _coconut_where_n_0 = m.measIters  #318 (line in Coconut source)
    def _coconut_where_whole_0(x: int) -> int:  #319 (line in Coconut source)
        return round(x / _coconut_where_n_0)  #319 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_whole_0, None, lambda: {"int": lambda: int})  #319 (line in Coconut source)


    return _coconut_tail_call_of(m._replace)(  #307 (line in Coconut source)
        measTime=m.measTime / _coconut_where_n_0,  #308 (line in Coconut source)
        measCpuTime=m.measCpuTime / _coconut_where_n_0,  #309 (line in Coconut source)
        measCycles=fmap(_coconut_where_whole_0, m.measCycles),  #310 (line in Coconut source)
        measNumGcs=fmap(_coconut_where_whole_0, m.measNumGcs),  #311 (line in Coconut source)
        measBytesCopied=fmap(_coconut_where_whole_0, m.measBytesCopied),  #312 (line in Coconut source)
        measMutatorWallSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measMutatorWallSeconds),  #313 (line in Coconut source)
        measMutatorCpuSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measMutatorCpuSeconds),  #314 (line in Coconut source)
        measGcWallSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measGcWallSeconds),  #315 (line in Coconut source)
        measGcCpuSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measGcCpuSeconds))  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rescale)  #301 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def measure(func: _coconut.typing.Callable[[Measured], _coconut_typevar_A_10], measured: _coconut.typing.Iterable[Measured]) -> Vector[_coconut_typevar_A_10]:  #322 (line in Coconut source)
    """
    measure :: Unbox a => (Measured -> a) -> Vector Measured -> Vector a
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(map(func, measured))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measure)  #322 (line in Coconut source)


__all__ = [  #329 (line in Coconut source)
    "Benchmarkable",  #330 (line in Coconut source)
    "toBenchmarkable",  #331 (line in Coconut source)
    "whnf",  #332 (line in Coconut source)
    "nf",  #333 (line in Coconut source)
    "whnfIO",  #334 (line in Coconut source)
    "nfIO",  #335 (line in Coconut source)
    "whnfAppIO",  #336 (line in Coconut source)
    "nfAppIO",  #337 (line in Coconut source)
    "perBatchEnvWithCleanup",  #338 (line in Coconut source)
    "perBatchEnv",  #339 (line in Coconut source)
    "perRunEnvWithCleanup",  #340 (line in Coconut source)
    "perRunEnv",  #341 (line in Coconut source)
    "FakeEnvironment",  #342 (line in Coconut source)
    "fakeEnvironment",  #343 (line in Coconut source)
    "Benchmark",  #344 (line in Coconut source)
    "bench",  #345 (line in Coconut source)
    "bgroup",  #346 (line in Coconut source)
    "envWithCleanup",  #347 (line in Coconut source)
    "env",  #348 (line in Coconut source)
    "addPrefix",  #349 (line in Coconut source)
    "benchNames",  #350 (line in Coconut source)
    "Measured",  #351 (line in Coconut source)
    "measureAccessors_",  #352 (line in Coconut source)
    "measureKeys",  #353 (line in Coconut source)
    "measureAccessors",  #354 (line in Coconut source)
    "rescale",  #355 (line in Coconut source)
    "measure",  #356 (line in Coconut source)
    "Environment",  #357 (line in Coconut source)
    "Bench",  #358 (line in Coconut source)
    "BenchGroup"]  #359 (line in Coconut source)
