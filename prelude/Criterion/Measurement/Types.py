#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe3a66d2e

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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


class Benchmarkable(_coconut.NamedTuple("Benchmarkable", [("allocEnv", '_coconut.typing.Callable[[int], IO[T.Any]]'), ("cleanEnv", '_coconut.typing.Callable[[int, T.Any], IO[T.Any]]'), ("runRepeatedly", '_coconut.typing.Callable[[T.Any, int], IO[T.Any]]'), ("perRun", 'bool')])):  #22 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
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

    if TYPE_CHECKING:  #185 (line in Coconut source)
        def __show__(self: Benchmark) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #185 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #185 (line in Coconut source)
                if _coconut.isinstance(self, Environment) or _coconut.isinstance(self, Bench) or _coconut.isinstance(self, BenchGroup):  #185 (line in Coconut source)
                    pass  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #185 (line in Coconut source)
            if _coconut.isinstance(self, Environment):  #187 (line in Coconut source)
                func = self.func  #187 (line in Coconut source)
                return ("Environment _ _" + func(fakeEnvironment).__show__())  #188 (line in Coconut source)
            if _coconut.isinstance(self, Bench):  #190 (line in Coconut source)
                _coconut_case_name_0 = self.name  #190 (line in Coconut source)
                return f'Benchmark "{_coconut_case_name_0}"'  #190 (line in Coconut source)
            if _coconut.isinstance(self, BenchGroup):  #191 (line in Coconut source)
                _coconut_case_name_1 = self.name  #191 (line in Coconut source)
                return f'BenchGroup "{_coconut_case_name_1}"'  #191 (line in Coconut source)


            raise _coconut.NotImplementedError  #185 (line in Coconut source)
    else:  #185 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #185 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #185 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #185 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #185 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
            if not _coconut_match_check_0:  #187 (line in Coconut source)
                if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #187 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Environment):  #187 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Environment and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Environment, 'Environment', 3)  #187 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #187 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_1[2]  #187 (line in Coconut source)
                            if not _coconut_match_kwargs:  #187 (line in Coconut source)
                                _coconut_match_check_0 = True  #187 (line in Coconut source)
                if _coconut_match_check_0:  #187 (line in Coconut source)
                    func = _coconut_match_set_name_func  #187 (line in Coconut source)

                    return ("Environment _ _" + func(fakeEnvironment).__show__())  #188 (line in Coconut source)

            if not _coconut_match_check_0:  #190 (line in Coconut source)
                if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #190 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Bench):  #190 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Bench and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Bench, 'Bench', 2)  #190 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #190 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_3[0]  #190 (line in Coconut source)
                            if not _coconut_match_kwargs:  #190 (line in Coconut source)
                                _coconut_match_check_0 = True  #190 (line in Coconut source)
                if _coconut_match_check_0:  #190 (line in Coconut source)
                    name = _coconut_match_set_name_name  #190 (line in Coconut source)

                    return f'Benchmark "{name}"'  #190 (line in Coconut source)

            if not _coconut_match_check_0:  #191 (line in Coconut source)
                if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #191 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, BenchGroup):  #191 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is BenchGroup and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, BenchGroup, 'BenchGroup', 2)  #191 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #191 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #191 (line in Coconut source)
                            if not _coconut_match_kwargs:  #191 (line in Coconut source)
                                _coconut_match_check_0 = True  #191 (line in Coconut source)
                if _coconut_match_check_0:  #191 (line in Coconut source)
                    name = _coconut_match_set_name_name  #191 (line in Coconut source)

                    return f'BenchGroup "{name}"'  #191 (line in Coconut source)



            if _coconut_match_check_0 is False:  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #166 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Benchmark = _coconut.class_named(_coconut_py_str('Benchmark'))(_coconut_union_Benchmark)  #166 (line in Coconut source)
class Environment(_coconut_union_Benchmark, _coconut.NamedTuple("Environment", [("setup", 'IO[T.Any]'), ("cleanup", '_coconut.typing.Callable[[T.Any], IO[T.Any]]'), ("func", '_coconut.typing.Callable[[T.Any], Benchmark]')]), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('setup', 'cleanup', 'func')  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        setup: IO[T.Any]  #175 (line in Coconut source)
        cleanup: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #175 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], Benchmark]  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (setup, cleanup, func,) = _coconut.data_field_getters(3)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('setup', 'cleanup', 'func'))  #175 (line in Coconut source)

class Bench(_coconut_union_Benchmark, _coconut.NamedTuple("Bench", [("name", 'str'), ("run", 'Benchmarkable')]), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('name', 'run')  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        name: str  #181 (line in Coconut source)
        run: Benchmarkable  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, run,) = _coconut.data_field_getters(2)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'run'))  #181 (line in Coconut source)
class BenchGroup(_coconut_union_Benchmark, _coconut.NamedTuple("BenchGroup", [("name", 'str'), ("benchmarks", 'T.Tuple[Benchmark, ...]')]), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('name', 'benchmarks')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        name: str  #182 (line in Coconut source)
        benchmarks: T.Tuple[Benchmark, ...]  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, benchmarks,) = _coconut.data_field_getters(2)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'benchmarks'))  #182 (line in Coconut source)

if TYPE_CHECKING:  #166 (line in Coconut source)
    Benchmark = Environment | Bench | BenchGroup  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    _coconut_union_Benchmark.__union_variants__ = (Environment, Bench, BenchGroup)  #166 (line in Coconut source)
    _coconut_union_Benchmark.__union__ = _coconut_union_Benchmark  #166 (line in Coconut source)
    Benchmark = _coconut_union_Benchmark  #166 (line in Coconut source)

def bench(name: str, run: Benchmarkable) -> Benchmark:  #194 (line in Coconut source)
    """
    bench :: String -> Benchmarkable -> Benchmark
    """  #197 (line in Coconut source)
    return Bench(name, run)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bench)  #194 (line in Coconut source)


def bgroup(name: str, benchmarks: _coconut.typing.Iterable[Benchmark]) -> Benchmark:  #201 (line in Coconut source)
    """
    bgroup :: String -> [Benchmark] -> Benchmark
    """  #204 (line in Coconut source)
    return BenchGroup(name, tuple(benchmarks))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgroup)  #201 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #208 (line in Coconut source)

def envWithCleanup(  #208 (line in Coconut source)
    setup: IO[_coconut_typevar_A_8],  #209 (line in Coconut source)
    cleanup: _coconut.typing.Callable[[_coconut_typevar_A_8], IO[T.Any]],  #210 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_8], Benchmark]  #211 (line in Coconut source)
    ) -> Benchmark:  #212 (line in Coconut source)
    """
    envWithCleanup :: NFData env => IO env -> (env -> IO a) -> (env -> Benchmark) -> Benchmark
    """  #215 (line in Coconut source)
    return Environment(setup, cleanup, func)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envWithCleanup)  #208 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def env(setup: IO[_coconut_typevar_A_9], func: _coconut.typing.Callable[[_coconut_typevar_A_9], Benchmark]) -> Benchmark:  #219 (line in Coconut source)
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
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(envWithCleanup)(setup, _nothing_to_do, func)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(env)  #219 (line in Coconut source)


def addPrefix(prefix: str, name: str) -> str:  #237 (line in Coconut source)
    """
    addPrefix :: String -> String -> String
    """  #240 (line in Coconut source)
    return f"{prefix}/{name}" if prefix else name  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPrefix)  #237 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def benchNames(benchmark: Benchmark) -> T.List[str]:  #244 (line in Coconut source)
        """
    benchNames :: Benchmark -> [String]
    -- with their groups' names: ["fib/10", "fib/20"]
    """  #244 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #244 (line in Coconut source)
            if _coconut.isinstance(benchmark, Environment) or _coconut.isinstance(benchmark, Bench) or _coconut.isinstance(benchmark, BenchGroup):  #244 (line in Coconut source)
                pass  #244 (line in Coconut source)
            else:  #244 (line in Coconut source)
                _coconut.match_must_be_total(benchmark)  #244 (line in Coconut source)
        if _coconut.isinstance(benchmark, Environment):  #250 (line in Coconut source)
            func = benchmark.func  #250 (line in Coconut source)
            return benchNames(func(fakeEnvironment))  #250 (line in Coconut source)
        if _coconut.isinstance(benchmark, Bench):  #251 (line in Coconut source)
            _coconut_case_name_2 = benchmark.name  #251 (line in Coconut source)
            return [_coconut_case_name_2,]  #251 (line in Coconut source)
        if _coconut.isinstance(benchmark, BenchGroup):  #252 (line in Coconut source)
            _coconut_case_name_3 = benchmark.name  #252 (line in Coconut source)
            benchmarks = benchmark.benchmarks  #252 (line in Coconut source)
            return [addPrefix(_coconut_case_name_3, x) for b in benchmarks for x in benchNames(b)]  #253 (line in Coconut source)


        # Measurements:


        raise _coconut.NotImplementedError  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_match_params('1 benchmark', {"benchmark": 'Benchmark', "return": 'T.List[str]'})  #244 (line in Coconut source)
    def benchNames(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """
    benchNames :: Benchmark -> [String]
    -- with their groups' names: ["fib/10", "fib/20"]
    """  #244 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #244 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #244 (line in Coconut source)
        while True:  #244 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #244 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
            if not _coconut_match_check_1:  #250 (line in Coconut source)
                if _coconut_match_args_len == 1:  #250 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #250 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Environment):  #250 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Environment and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, Environment, 'Environment', 3)  #250 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #250 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_7[2]  #250 (line in Coconut source)
                            if not _coconut_match_kwargs:  #250 (line in Coconut source)
                                _coconut_match_check_1 = True  #250 (line in Coconut source)
                if _coconut_match_check_1:  #250 (line in Coconut source)
                    func = _coconut_match_set_name_func  #250 (line in Coconut source)

                    try:  #250 (line in Coconut source)
                        _coconut_tre_check_0 = benchNames is _coconut_recursive_func_0  #250 (line in Coconut source)
                    except _coconut.NameError:  #250 (line in Coconut source)
                        _coconut_tre_check_0 = False  #250 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #250 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func(fakeEnvironment))  #250 (line in Coconut source)
                        continue  #250 (line in Coconut source)
                    else:  #250 (line in Coconut source)
                        return _coconut_tail_call_of(benchNames)(func(fakeEnvironment))  #250 (line in Coconut source)


            if not _coconut_match_check_1:  #251 (line in Coconut source)
                if _coconut_match_args_len == 1:  #251 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #251 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Bench):  #251 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Bench and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Bench, 'Bench', 2)  #251 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #251 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_9[0]  #251 (line in Coconut source)
                            if not _coconut_match_kwargs:  #251 (line in Coconut source)
                                _coconut_match_check_1 = True  #251 (line in Coconut source)
                if _coconut_match_check_1:  #251 (line in Coconut source)
                    name = _coconut_match_set_name_name  #251 (line in Coconut source)

                    return [name,]  #251 (line in Coconut source)

            if not _coconut_match_check_1:  #252 (line in Coconut source)
                if _coconut_match_args_len == 1:  #252 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #252 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, BenchGroup):  #252 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is BenchGroup and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, BenchGroup, 'BenchGroup', 2)  #252 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #252 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_11[0]  #252 (line in Coconut source)
                            _coconut_match_set_name_benchmarks = _coconut_match_temp_11[1]  #252 (line in Coconut source)
                            if not _coconut_match_kwargs:  #252 (line in Coconut source)
                                _coconut_match_check_1 = True  #252 (line in Coconut source)
                if _coconut_match_check_1:  #252 (line in Coconut source)
                    name = _coconut_match_set_name_name  #252 (line in Coconut source)
                    benchmarks = _coconut_match_set_name_benchmarks  #252 (line in Coconut source)

                    return [addPrefix(name, x) for b in benchmarks for x in benchNames(b)]  #253 (line in Coconut source)






            if _coconut_match_check_1 is False:  #244 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def benchNames', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)
            return None  #244 (line in Coconut source)

    _coconut_recursive_func_0 = benchNames  #244 (line in Coconut source)



@deriving(Read)  #260 (line in Coconut source)
class Measured(_coconut.NamedTuple("Measured", [("measTime", 'float'), ("measCpuTime", 'float'), ("measCycles", 'Maybe[int]'), ("measIters", 'int'), ("measAllocated", 'Maybe[int]'), ("measPeakMbAllocated", 'Maybe[int]'), ("measNumGcs", 'Maybe[int]'), ("measBytesCopied", 'Maybe[int]'), ("measMutatorWallSeconds", 'Maybe[float]'), ("measMutatorCpuSeconds", 'Maybe[float]'), ("measGcWallSeconds", 'Maybe[float]'), ("measGcCpuSeconds", 'Maybe[float]')])):  #261 (line in Coconut source)
    """
    data Measured = Measured
      { measTime, measCpuTime :: Double, measCycles, measIters, measAllocated
      , measPeakMbAllocated, measNumGcs, measBytesCopied :: Int64
      , measMutatorWallSeconds, measMutatorCpuSeconds, measGcWallSeconds
      , measGcCpuSeconds :: Double }
    -- what running something measIters times took. What Python can't tell
    --  (cycles, and how much was allocated and copied) is Nothing, for which
    --  Haskell has special numbers
    """  #284 (line in Coconut source)

    __slots__ = ()  #261 (line in Coconut source)
    _coconut_is_data = True  #261 (line in Coconut source)
    __match_args__ = ('measTime', 'measCpuTime', 'measCycles', 'measIters', 'measAllocated', 'measPeakMbAllocated', 'measNumGcs', 'measBytesCopied', 'measMutatorWallSeconds', 'measMutatorCpuSeconds', 'measGcWallSeconds', 'measGcCpuSeconds')  #261 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #261 (line in Coconut source)
    def __eq__(self, other):  #261 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #261 (line in Coconut source)
    def __hash__(self):  #261 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #261 (line in Coconut source)
    if not TYPE_CHECKING:  #261 (line in Coconut source)
        measTime: float  #261 (line in Coconut source)
        measCpuTime: float  #261 (line in Coconut source)
        measCycles: Maybe[int]  #261 (line in Coconut source)
        measIters: int  #261 (line in Coconut source)
        measAllocated: Maybe[int]  #261 (line in Coconut source)
        measPeakMbAllocated: Maybe[int]  #261 (line in Coconut source)
        measNumGcs: Maybe[int]  #261 (line in Coconut source)
        measBytesCopied: Maybe[int]  #261 (line in Coconut source)
        measMutatorWallSeconds: Maybe[float]  #261 (line in Coconut source)
        measMutatorCpuSeconds: Maybe[float]  #261 (line in Coconut source)
        measGcWallSeconds: Maybe[float]  #261 (line in Coconut source)
        measGcCpuSeconds: Maybe[float]  #261 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #261 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #261 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #261 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #261 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #261 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (measTime, measCpuTime, measCycles, measIters, measAllocated, measPeakMbAllocated, measNumGcs, measBytesCopied, measMutatorWallSeconds, measMutatorCpuSeconds, measGcWallSeconds, measGcCpuSeconds,) = _coconut.data_field_getters(12)  #261 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #261 (line in Coconut source)
    def __new__(cls,  #261 (line in Coconut source)
        measTime: float,  #262 (line in Coconut source)
        measCpuTime: float,  #263 (line in Coconut source)
        measCycles: Maybe[int],  #264 (line in Coconut source)
        measIters: int,  #265 (line in Coconut source)
        measAllocated: Maybe[int]=nothing,  #266 (line in Coconut source)
        measPeakMbAllocated: Maybe[int]=nothing,  #267 (line in Coconut source)
        measNumGcs: Maybe[int]=nothing,  #268 (line in Coconut source)
        measBytesCopied: Maybe[int]=nothing,  #269 (line in Coconut source)
        measMutatorWallSeconds: Maybe[float]=nothing,  #270 (line in Coconut source)
        measMutatorCpuSeconds: Maybe[float]=nothing,  #271 (line in Coconut source)
        measGcWallSeconds: Maybe[float]=nothing,  #272 (line in Coconut source)
        measGcCpuSeconds: Maybe[float]=nothing):  #273 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (measTime, measCpuTime, measCycles, measIters, measAllocated, measPeakMbAllocated, measNumGcs, measBytesCopied, measMutatorWallSeconds, measMutatorCpuSeconds, measGcWallSeconds, measGcCpuSeconds))  #261 (line in Coconut source)
    if not TYPE_CHECKING:  #261 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1], 6: __new__.__defaults__[2], 7: __new__.__defaults__[3], 8: __new__.__defaults__[4], 9: __new__.__defaults__[5], 10: __new__.__defaults__[6], 11: __new__.__defaults__[7]}  #261 (line in Coconut source)
        _field_defaults = {"measAllocated": __new__.__defaults__[0], "measPeakMbAllocated": __new__.__defaults__[1], "measNumGcs": __new__.__defaults__[2], "measBytesCopied": __new__.__defaults__[3], "measMutatorWallSeconds": __new__.__defaults__[4], "measMutatorCpuSeconds": __new__.__defaults__[5], "measGcWallSeconds": __new__.__defaults__[6], "measGcCpuSeconds": __new__.__defaults__[7]}  #261 (line in Coconut source)

    @_coconut_tco  #286 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #286 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(self))  #286 (line in Coconut source)


    @staticmethod  #288 (line in Coconut source)
    @_coconut_tco  #289 (line in Coconut source)
    def __parseJSON__(value: T.Any) -> T.Any:  #289 (line in Coconut source)
        @_coconut_tco  #290 (line in Coconut source)
        def _coconut_lambda_0(fields: _Fields):  #290 (line in Coconut source)
            return _coconut_tail_call_of(Measured)(*fields)  #290 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_Fields": lambda: _Fields})  #290 (line in Coconut source)



        return _coconut_tail_call_of((fmap))(_coconut_lambda_0, parseJSON(_Fields, value))  #290 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('measTime', 'measCpuTime', 'measCycles', 'measIters', 'measAllocated', 'measPeakMbAllocated', 'measNumGcs', 'measBytesCopied', 'measMutatorWallSeconds', 'measMutatorCpuSeconds', 'measGcWallSeconds', 'measGcCpuSeconds'))  #290 (line in Coconut source)

if TYPE_CHECKING:  #293 (line in Coconut source)
    _Fields = _coconut.TypeAliasType("_Fields", '(_coconut.typing.Tuple[float, float, Maybe[int], int, Maybe[int], Maybe[int], Maybe[int], Maybe[int], Maybe[float], Maybe[float], Maybe[float], Maybe[float]])')  # type: _coconut.typing.TypeAlias  #293 (line in Coconut source)
else:  #293 (line in Coconut source)
    _Fields = _coconut_type_alias('_Fields', '(_coconut.typing.Tuple[float, float, Maybe[int], int, Maybe[int], Maybe[int], Maybe[int], Maybe[int], Maybe[float], Maybe[float], Maybe[float], Maybe[float]])', _coconut.globals())  #293 (line in Coconut source)



#: measureAccessors_ :: [(String, (Measured -> Maybe Double, String))]
measureAccessors_: _coconut.typing.Sequence[((_coconut.typing.Tuple[str, (_coconut.typing.Tuple[_coconut.typing.Callable[[Measured], Maybe[float]], str])]))] = [  #300 (line in Coconut source)
    ("time", (_coconut_base_compose((((lambda _coconut_obj: _coconut_obj.measTime) if TYPE_CHECKING else _coconut.operator.attrgetter("measTime"))), (Just, 0, False)), "wall-clock time")),  #301 (line in Coconut source)
    ("cpuTime", (_coconut_base_compose((((lambda _coconut_obj: _coconut_obj.measCpuTime) if TYPE_CHECKING else _coconut.operator.attrgetter("measCpuTime"))), (Just, 0, False)), "CPU time")),  #302 (line in Coconut source)
    ("cycles", ((((lambda _coconut_obj: _coconut_obj.measCycles) if TYPE_CHECKING else _coconut.operator.attrgetter("measCycles"))), "CPU cycles")),  #303 (line in Coconut source)
    ("iters", (_coconut_base_compose((((lambda _coconut_obj: _coconut_obj.measIters) if TYPE_CHECKING else _coconut.operator.attrgetter("measIters"))), (float, 0, False), (Just, 0, False)), "loop iterations")),  #304 (line in Coconut source)
    ("allocated", ((((lambda _coconut_obj: _coconut_obj.measAllocated) if TYPE_CHECKING else _coconut.operator.attrgetter("measAllocated"))), "bytes allocated")),  #305 (line in Coconut source)
    ("peakMbAllocated", ((((lambda _coconut_obj: _coconut_obj.measPeakMbAllocated) if TYPE_CHECKING else _coconut.operator.attrgetter("measPeakMbAllocated"))), "peak megabytes allocated")),  #306 (line in Coconut source)
    ("numGcs", ((((lambda _coconut_obj: _coconut_obj.measNumGcs) if TYPE_CHECKING else _coconut.operator.attrgetter("measNumGcs"))), "number of garbage collections")),  #307 (line in Coconut source)
    ("bytesCopied", ((((lambda _coconut_obj: _coconut_obj.measBytesCopied) if TYPE_CHECKING else _coconut.operator.attrgetter("measBytesCopied"))), "number of bytes copied during GC")),  #308 (line in Coconut source)
    ("mutatorWallSeconds", ((((lambda _coconut_obj: _coconut_obj.measMutatorWallSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measMutatorWallSeconds"))), "wall-clock time outside of GC")),  #309 (line in Coconut source)
    ("mutatorCpuSeconds", ((((lambda _coconut_obj: _coconut_obj.measMutatorCpuSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measMutatorCpuSeconds"))), "CPU time spent outside of GC")),  #310 (line in Coconut source)
    ("gcWallSeconds", ((((lambda _coconut_obj: _coconut_obj.measGcWallSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measGcWallSeconds"))), "wall-clock time spent doing GC")),  #311 (line in Coconut source)
    ("gcCpuSeconds", ((((lambda _coconut_obj: _coconut_obj.measGcCpuSeconds) if TYPE_CHECKING else _coconut.operator.attrgetter("measGcCpuSeconds"))), "CPU time spent doing GC"))]  #312 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #300 (line in Coconut source)

#: measureKeys :: [String]
#: -- the names of what's measured
measureKeys: T.List[str] = [name for name, _ in measureAccessors_]  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)

#: measureAccessors :: Map String (Measured -> Maybe Double, String)
#: -- how to get each of them, and what it is
measureAccessors: T.Mapping[str, (_coconut.typing.Tuple[_coconut.typing.Callable[[Measured], Maybe[float]], str])] = frozendict(  #321 (line in Coconut source)
    measureAccessors_)  #322 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #321 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def rescale(m: Measured) -> Measured:  #326 (line in Coconut source)
    """
    rescale :: Measured -> Measured
    -- for one iteration, except for measIters, measAllocated, and
    --  measPeakMbAllocated
    """  #331 (line in Coconut source)
    _coconut_where_n_0 = m.measIters  #343 (line in Coconut source)
    def _coconut_where_whole_0(x: int) -> int:  #344 (line in Coconut source)
        return round(x / _coconut_where_n_0)  #344 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_whole_0, None, lambda: {"int": lambda: int})  #344 (line in Coconut source)


    return _coconut_tail_call_of(m._replace)(  #332 (line in Coconut source)
        measTime=m.measTime / _coconut_where_n_0,  #333 (line in Coconut source)
        measCpuTime=m.measCpuTime / _coconut_where_n_0,  #334 (line in Coconut source)
        measCycles=fmap(_coconut_where_whole_0, m.measCycles),  #335 (line in Coconut source)
        measNumGcs=fmap(_coconut_where_whole_0, m.measNumGcs),  #336 (line in Coconut source)
        measBytesCopied=fmap(_coconut_where_whole_0, m.measBytesCopied),  #337 (line in Coconut source)
        measMutatorWallSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measMutatorWallSeconds),  #338 (line in Coconut source)
        measMutatorCpuSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measMutatorCpuSeconds),  #339 (line in Coconut source)
        measGcWallSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measGcWallSeconds),  #340 (line in Coconut source)
        measGcCpuSeconds=fmap((_coconut_complex_partial(_coconut.operator.truediv, {1: _coconut_where_n_0}, 2, ())), m.measGcCpuSeconds))  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rescale)  #326 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def measure(func: _coconut.typing.Callable[[Measured], _coconut_typevar_A_10], measured: _coconut.typing.Iterable[Measured]) -> Vector[_coconut_typevar_A_10]:  #347 (line in Coconut source)
    """
    measure :: Unbox a => (Measured -> a) -> Vector Measured -> Vector a
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(map(func, measured))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measure)  #347 (line in Coconut source)


__all__ = [  #354 (line in Coconut source)
    "Benchmarkable",  #355 (line in Coconut source)
    "toBenchmarkable",  #356 (line in Coconut source)
    "whnf",  #357 (line in Coconut source)
    "nf",  #358 (line in Coconut source)
    "whnfIO",  #359 (line in Coconut source)
    "nfIO",  #360 (line in Coconut source)
    "whnfAppIO",  #361 (line in Coconut source)
    "nfAppIO",  #362 (line in Coconut source)
    "perBatchEnvWithCleanup",  #363 (line in Coconut source)
    "perBatchEnv",  #364 (line in Coconut source)
    "perRunEnvWithCleanup",  #365 (line in Coconut source)
    "perRunEnv",  #366 (line in Coconut source)
    "FakeEnvironment",  #367 (line in Coconut source)
    "fakeEnvironment",  #368 (line in Coconut source)
    "Benchmark",  #369 (line in Coconut source)
    "bench",  #370 (line in Coconut source)
    "bgroup",  #371 (line in Coconut source)
    "envWithCleanup",  #372 (line in Coconut source)
    "env",  #373 (line in Coconut source)
    "addPrefix",  #374 (line in Coconut source)
    "benchNames",  #375 (line in Coconut source)
    "Measured",  #376 (line in Coconut source)
    "measureAccessors_",  #377 (line in Coconut source)
    "measureKeys",  #378 (line in Coconut source)
    "measureAccessors",  #379 (line in Coconut source)
    "rescale",  #380 (line in Coconut source)
    "measure",  #381 (line in Coconut source)
    "Environment",  #382 (line in Coconut source)
    "Bench",  #383 (line in Coconut source)
    "BenchGroup"]  #384 (line in Coconut source)
