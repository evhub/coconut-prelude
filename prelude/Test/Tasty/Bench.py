#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2faf7a0d

# Compiled with Coconut version 3.4.0-post_dev120
# This file was compiled from ../../../prelude-source/Test/Tasty/Bench.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Bench (the tasty-bench package): benchmarks, as tests for tasty.

    def fibo(n: int) -> int = n if n < 2 else fibo(n - 1) + fibo(n - 2)

    main = defaultMain([
        bgroup("fibonacci", [
            bench("tenth", nf(fibo, 10)),
            bcompare("tenth", bench("twentieth", nf(fibo, 20))),
        ]),
    ])

prints something like

    All
      fibonacci
        tenth:     OK
          9.52 μs ± 410 ns
        twentieth: OK
          1.21 ms ±  63 μs, 127.10x

Each is run for more and more iterations until the time is known to within 5%
(--stdev changes that), or until its --timeout. --csv saves the results, --svg
draws them, and --baseline compares them with some that were saved, failing if
any are slower by more than --fail-if-slower percent.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev120', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)
import collections  #29 (line in Coconut source)
import gc as _gc  #30 (line in Coconut source)
import itertools as _it  #31 (line in Coconut source)
import math as _math  #32 (line in Coconut source)
import time as _time  #33 (line in Coconut source)
from html import escape as _escape  #34 (line in Coconut source)

from prelude.base.classes import fmap  #36 (line in Coconut source)
from prelude.base.classes import bind  #36 (line in Coconut source)
from prelude.base.classes import pure  #36 (line in Coconut source)
from prelude.base.classes import seqM  #36 (line in Coconut source)
from prelude.base.deriving import deriving  #37 (line in Coconut source)
from prelude.base.deriving import Read  #37 (line in Coconut source)
from prelude.base.do_notation import do  #38 (line in Coconut source)
from prelude.base.io import IO  #39 (line in Coconut source)
from prelude.base.io import readFile  #39 (line in Coconut source)
from prelude.base.io import writeFile  #39 (line in Coconut source)
from prelude.base.show import show  #40 (line in Coconut source)
from prelude.base.types import Just  #41 (line in Coconut source)
from prelude.base.types import Maybe  #41 (line in Coconut source)
from prelude.base.types import Nothing  #41 (line in Coconut source)
from prelude.base.types import Unit  #41 (line in Coconut source)
from prelude.base.types import either  #41 (line in Coconut source)
from prelude.base.types import error  #41 (line in Coconut source)
from prelude.base.types import maybe  #41 (line in Coconut source)
from prelude.base.types import nothing  #41 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #42 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #43 (line in Coconut source)
from prelude.Control.DeepSeq import force  #52 (line in Coconut source)
from prelude.Control.DeepSeq import rnf  #52 (line in Coconut source)
from prelude.Control.Monad import mapM  #53 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #53 (line in Coconut source)
from prelude.Data.Csv import HasHeader  #54 (line in Coconut source)
from prelude.Data.Csv import decode as _decode_csv  #54 (line in Coconut source)
from prelude.Data.Csv import encode as _encode_csv  #54 (line in Coconut source)
from prelude.System.Exit import exitFailure  #55 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #55 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #56 (line in Coconut source)
from prelude.System.IO import stderr  #56 (line in Coconut source)
from prelude.Test.Tasty import withResource  #57 (line in Coconut source)
from prelude.Test.Tasty.CmdLine import parseOptions  #58 (line in Coconut source)
from prelude.Test.Tasty.Core import After  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import AllSucceed  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import AskOptions  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import PlusTestOptions  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import SingleTest  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import TestGroup  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import Time  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import WithResource  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import after_  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import foldTestTree0  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import resultSuccessful  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import testGroup  #59 (line in Coconut source)
from prelude.Test.Tasty.Core import trivialFold  #59 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Ingredient  #72 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Reporter  #72 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import TestReporter  #72 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import composeReporters  #72 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import ingredientOptions  #72 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import tryIngredients  #72 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ConsoleReporter import MinDurationToReport  #80 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ConsoleReporter import consoleTestReporter  #80 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ListTests import listingTests  #84 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ListTests import testsNames  #84 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #85 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #85 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #85 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #85 (line in Coconut source)
from prelude.Test.Tasty.Options import setOption  #85 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NoTimeout  #92 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NumThreads  #92 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import Timeout  #92 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import TimeoutAfter  #92 (line in Coconut source)
from prelude.Test.Tasty.Patterns import exprMatches  #93 (line in Coconut source)
from prelude.Test.Tasty.Patterns import parseExpr  #93 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import EQ  #94 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NF  #94 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #94 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Expr  #94 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Field  #94 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import IntLit  #94 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Path  #94 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import StringLit  #94 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Sub  #94 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #105 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #105 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result  #105 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #105 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #105 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #105 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #105 (line in Coconut source)
from prelude.Test.Tasty.Run import Done  #114 (line in Coconut source)
from prelude.Test.Tasty.Run import NotStarted  #114 (line in Coconut source)
from prelude.Test.Tasty.Run import StatusMap  #114 (line in Coconut source)
from prelude.Text.Read import readMaybe  #115 (line in Coconut source)


#: a TestTree, with a Benchmarkable at each of its leaves
if TYPE_CHECKING:  #119 (line in Coconut source)
    Benchmark = _coconut.TypeAliasType("Benchmark", 'TestTree')  # type: _coconut.typing.TypeAlias  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    Benchmark = _coconut_type_alias('Benchmark', 'TestTree', _coconut.globals())  #119 (line in Coconut source)



# Options:


@_coconut_tco  #125 (line in Coconut source)
def _percents(text: str) -> Maybe[float]:  #125 (line in Coconut source)
    """A positive number of percents, as a fraction."""  #126 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readMaybe(text, float), (lambda x: Just(x / 100) if x > 0 else nothing))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percents)  #125 (line in Coconut source)


class RelStDev(_coconut.NamedTuple("RelStDev", [("relStDev", 'float')]), IsOption):  #130 (line in Coconut source)
    """
    newtype RelStDev = RelStDev Double
    -- how exact a time has to be: the standard deviation, relative to it. If
    --  it's infinite, benchmarks are only run once
    """  #135 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('relStDev',)  #130 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        relStDev: float  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (relStDev,) = _coconut.data_field_getters(1)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    __optionName__ = "stdev"  #136 (line in Coconut source)
    __optionHelp__ = (  #137 (line in Coconut source)
        "Target relative standard deviation of measurements in percents (5 by default). Large values correspond to"  #138 (line in Coconut source)
        + " fast and loose benchmarks, and small ones to long and precise. If it takes far too long, consider setting"  #139 (line in Coconut source)
        + " --timeout, which will interrupt benchmarks, potentially before reaching the target deviation.")  #140 (line in Coconut source)

    @staticmethod  #143 (line in Coconut source)
    def __defaultValue__() -> RelStDev:  #144 (line in Coconut source)
        return RelStDev(0.05)  #144 (line in Coconut source)


    @staticmethod  #146 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[RelStDev]:  #147 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(RelStDev, _percents(text))  #147 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('relStDev',))  #147 (line in Coconut source)

class FailIfSlower(_coconut.NamedTuple("FailIfSlower", [("bound", 'float')]), IsOption):  #150 (line in Coconut source)
    """
    newtype FailIfSlower = FailIfSlower Double
    -- how much slower than the baseline a benchmark can be
    """  #154 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('bound',)  #150 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #150 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #150 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        bound: float  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bound,) = _coconut.data_field_getters(1)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    __optionName__ = "fail-if-slower"  #155 (line in Coconut source)
    __optionHelp__ = (  #156 (line in Coconut source)
        "Upper bound of acceptable slow down in percents. If a benchmark is unacceptably slower than baseline"  #157 (line in Coconut source)
        + " (see --baseline), it will be reported as failed.")  #158 (line in Coconut source)

    @staticmethod  #161 (line in Coconut source)
    def __defaultValue__() -> FailIfSlower:  #162 (line in Coconut source)
        return FailIfSlower(_math.inf)  #162 (line in Coconut source)


    @staticmethod  #164 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[FailIfSlower]:  #165 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #165 (line in Coconut source)
            FailIfSlower,  #166 (line in Coconut source)
            _percents(text))  #165 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bound',))  #165 (line in Coconut source)

class FailIfFaster(_coconut.NamedTuple("FailIfFaster", [("bound", 'float')]), IsOption):  #170 (line in Coconut source)
    """
    newtype FailIfFaster = FailIfFaster Double
    -- how much faster than the baseline a benchmark can be
    """  #174 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('bound',)  #170 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        bound: float  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bound,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    __optionName__ = "fail-if-faster"  #175 (line in Coconut source)
    __optionHelp__ = (  #176 (line in Coconut source)
        "Upper bound of acceptable speed up in percents. If a benchmark is unacceptably faster than baseline"  #177 (line in Coconut source)
        + " (see --baseline), it will be reported as failed.")  #178 (line in Coconut source)

    @staticmethod  #181 (line in Coconut source)
    def __defaultValue__() -> FailIfFaster:  #182 (line in Coconut source)
        return FailIfFaster(_math.inf)  #182 (line in Coconut source)


    @staticmethod  #184 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[FailIfFaster]:  #185 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #185 (line in Coconut source)
            FailIfFaster,  #186 (line in Coconut source)
            _percents(text))  #185 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bound',))  #185 (line in Coconut source)

class _coconut_union_TimeMode(_coconut.union_base, IsOption):  #190 (line in Coconut source)
    """
    data TimeMode = CpuTime | WallTime
    -- which clock to use
    """  #194 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    if TYPE_CHECKING:  #190 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CpuTime], _coconut.typing.Type[WallTime]], ...]]'  #190 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TimeMode]]'  #190 (line in Coconut source)
    else:  #190 (line in Coconut source)
        _coconut_union_variants = ('CpuTime', 'WallTime')  #190 (line in Coconut source)
    __optionName__ = "time-mode"  #199 (line in Coconut source)
    __optionHelp__ = 'Whether to measure CPU time ("cpu") or wall-clock time ("wall") (default: cpu)'  #200 (line in Coconut source)

    @staticmethod  #202 (line in Coconut source)
    def __defaultValue__() -> TimeMode:  #203 (line in Coconut source)
        return CpuTime()  #203 (line in Coconut source)


    @staticmethod  #205 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[TimeMode]:  #206 (line in Coconut source)
        if text == "cpu":  #208 (line in Coconut source)
            return _coconut_tail_call_of(Just)(CpuTime())  #207 (line in Coconut source)
        if text == "wall":  #210 (line in Coconut source)
            return _coconut_tail_call_of(Just)(WallTime())  #209 (line in Coconut source)
        return nothing  #211 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #190 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TimeMode = _coconut.class_named(_coconut_py_str('TimeMode'))(_coconut_union_TimeMode)  #190 (line in Coconut source)
class CpuTime(_coconut_union_TimeMode, _coconut.collections.namedtuple("CpuTime", ()), _coconut.union_variant, IsOption):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ()  #195 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)

class WallTime(_coconut_union_TimeMode, _coconut.collections.namedtuple("WallTime", ()), _coconut.union_variant, IsOption):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ()  #196 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #196 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #196 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #196 (line in Coconut source)
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    TimeMode: _coconut.typing.TypeAlias = CpuTime | WallTime  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    _coconut_union_TimeMode.__union_variants__ = (CpuTime, WallTime)  #190 (line in Coconut source)
    _coconut_union_TimeMode.__union__ = _coconut_union_TimeMode  #190 (line in Coconut source)
    TimeMode = _coconut_union_TimeMode  #190 (line in Coconut source)

class CsvPath(_coconut.NamedTuple("CsvPath", [("path", 'Maybe[str]')]), IsOption):  #215 (line in Coconut source)
    """
    newtype CsvPath = CsvPath FilePath
    -- the option is a Maybe CsvPath in Haskell
    """  #219 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('path',)  #215 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #215 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #215 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        path: Maybe[str]  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)
    __optionName__ = "csv"  #220 (line in Coconut source)
    __optionHelp__ = "File to write results in CSV format"  #221 (line in Coconut source)

    @staticmethod  #223 (line in Coconut source)
    def __defaultValue__() -> CsvPath:  #224 (line in Coconut source)
        return CsvPath(nothing)  #224 (line in Coconut source)


    @staticmethod  #226 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[CsvPath]:  #227 (line in Coconut source)
        return _coconut_tail_call_of(Just)(CsvPath(Just(text)))  #227 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #227 (line in Coconut source)

class SvgPath(_coconut.NamedTuple("SvgPath", [("path", 'Maybe[str]')]), IsOption):  #230 (line in Coconut source)
    """
    newtype SvgPath = SvgPath FilePath
    """  #233 (line in Coconut source)
    __slots__ = ()  #230 (line in Coconut source)
    _coconut_is_data = True  #230 (line in Coconut source)
    __match_args__ = ('path',)  #230 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #230 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #230 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #230 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #230 (line in Coconut source)
    def __eq__(self, other):  #230 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #230 (line in Coconut source)
    def __hash__(self):  #230 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #230 (line in Coconut source)
    if not TYPE_CHECKING:  #230 (line in Coconut source)
        path: Maybe[str]  #230 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #230 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #230 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #230 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #230 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #230 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #230 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #230 (line in Coconut source)
    __optionName__ = "svg"  #234 (line in Coconut source)
    __optionHelp__ = "File to plot results in SVG format"  #235 (line in Coconut source)

    @staticmethod  #237 (line in Coconut source)
    def __defaultValue__() -> SvgPath:  #238 (line in Coconut source)
        return SvgPath(nothing)  #238 (line in Coconut source)


    @staticmethod  #240 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[SvgPath]:  #241 (line in Coconut source)
        return _coconut_tail_call_of(Just)(SvgPath(Just(text)))  #241 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #241 (line in Coconut source)

class BaselinePath(_coconut.NamedTuple("BaselinePath", [("path", 'Maybe[str]')]), IsOption):  #244 (line in Coconut source)
    """
    newtype BaselinePath = BaselinePath FilePath
    """  #247 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    _coconut_is_data = True  #244 (line in Coconut source)
    __match_args__ = ('path',)  #244 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #244 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #244 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #244 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #244 (line in Coconut source)
    def __eq__(self, other):  #244 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #244 (line in Coconut source)
    def __hash__(self):  #244 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #244 (line in Coconut source)
    if not TYPE_CHECKING:  #244 (line in Coconut source)
        path: Maybe[str]  #244 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #244 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #244 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #244 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #244 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #244 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #244 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #244 (line in Coconut source)
    __optionName__ = "baseline"  #248 (line in Coconut source)
    __optionHelp__ = "File with baseline results in CSV format to compare against"  #249 (line in Coconut source)

    @staticmethod  #251 (line in Coconut source)
    def __defaultValue__() -> BaselinePath:  #252 (line in Coconut source)
        return BaselinePath(nothing)  #252 (line in Coconut source)


    @staticmethod  #254 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[BaselinePath]:  #255 (line in Coconut source)
        return _coconut_tail_call_of(Just)(BaselinePath(Just(text)))  #255 (line in Coconut source)


    # Measuring. (Times are in picoseconds.)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #255 (line in Coconut source)

@deriving(Read)  #261 (line in Coconut source)
class Estimate(_coconut.NamedTuple("Estimate", [("estMean", 'int'), ("estStdev", 'int')])):  #262 (line in Coconut source)
    """
    data Estimate = Estimate {estMean :: Measurement, estStdev :: Word64}
    -- how long something takes, on average, and the standard deviation
    """  #266 (line in Coconut source)


    __slots__ = ()  #262 (line in Coconut source)
    _coconut_is_data = True  #262 (line in Coconut source)
    __match_args__ = ('estMean', 'estStdev')  #262 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #262 (line in Coconut source)
    def __eq__(self, other):  #262 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #262 (line in Coconut source)
    def __hash__(self):  #262 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #262 (line in Coconut source)
    if not TYPE_CHECKING:  #262 (line in Coconut source)
        estMean: int  #262 (line in Coconut source)
        estStdev: int  #262 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #262 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #262 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #262 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #262 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #262 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (estMean, estStdev,) = _coconut.data_field_getters(2)  #262 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #262 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('estMean', 'estStdev'))  #262 (line in Coconut source)

@deriving(Read)  #269 (line in Coconut source)
class WithLoHi(_coconut.NamedTuple("WithLoHi", [("estimate", 'Estimate'), ("low", 'float'), ("high", 'float')])):  #270 (line in Coconut source)
    """
    data WithLoHi a = WithLoHi a Double Double
    -- how much faster or slower than another it can be. A benchmark's result
    --  is one, shown as the description, which the reporters read
    """  #275 (line in Coconut source)


    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('estimate', 'low', 'high')  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        estimate: Estimate  #270 (line in Coconut source)
        low: float  #270 (line in Coconut source)
        high: float  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (estimate, low, high,) = _coconut.data_field_getters(3)  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('estimate', 'low', 'high'))  #270 (line in Coconut source)

if TYPE_CHECKING:  #278 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    def _clock(mode: TimeMode) -> int:  #278 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #278 (line in Coconut source)
            if _coconut.isinstance(mode, CpuTime) or _coconut.isinstance(mode, WallTime):  #278 (line in Coconut source)
                pass  #278 (line in Coconut source)
            else:  #278 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #278 (line in Coconut source)
        if _coconut.isinstance(mode, CpuTime):  #280 (line in Coconut source)
            return _time.process_time_ns()  #280 (line in Coconut source)
        if _coconut.isinstance(mode, WallTime):  #281 (line in Coconut source)
            return _time.perf_counter_ns()  #281 (line in Coconut source)


        raise _coconut.NotImplementedError  #278 (line in Coconut source)
else:  #278 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'TimeMode', "return": 'int'})  #278 (line in Coconut source)
    def _clock(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #278 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #278 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #278 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #278 (line in Coconut source)
        if not _coconut_match_check_0:  #280 (line in Coconut source)
            if _coconut_match_args_len == 1:  #280 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CpuTime):  #280 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, CpuTime, 'CpuTime', 0)  #280 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_0 = True  #280 (line in Coconut source)
            if _coconut_match_check_0:  #280 (line in Coconut source)

                return _coconut_tail_call_of(_time.process_time_ns)()  #280 (line in Coconut source)

        if not _coconut_match_check_0:  #281 (line in Coconut source)
            if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, WallTime):  #281 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, WallTime, 'WallTime', 0)  #281 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_0 = True  #281 (line in Coconut source)
            if _coconut_match_check_0:  #281 (line in Coconut source)

                return _coconut_tail_call_of(_time.perf_counter_ns)()  #281 (line in Coconut source)



        if _coconut_match_check_0 is False:  #278 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _clock', _coconut_match_args, _coconut_match_kwargs)  #278 (line in Coconut source)




class Benchmarkable(_coconut.NamedTuple("Benchmarkable", [("unBenchmarkable", '_coconut.typing.Callable[[int], IO[T.Any]]')]), IsTest):  #284 (line in Coconut source)
    """
    newtype Benchmarkable = Benchmarkable {unBenchmarkable :: Word64 -> IO ()}
    -- runs something a number of times. Make one with nf, whnf, nfIO, ...
    """  #288 (line in Coconut source)
    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ('unBenchmarkable',)  #284 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #284 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #284 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        unBenchmarkable: _coconut.typing.Callable[[int], IO[T.Any]]  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unBenchmarkable,) = _coconut.data_field_getters(1)  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)
    __testOptions__ = [  #289 (line in Coconut source)
        Option(RelStDev), Option(FailIfSlower), Option(FailIfFaster), Option(TimeMode)]  #290 (line in Coconut source)

    @_coconut_tco  #293 (line in Coconut source)
    def __run__(self, options: OptionSet, report: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #293 (line in Coconut source)
        if lookupOption(NumThreads, options).getNumThreads != 1:  #294 (line in Coconut source)
            return _coconut_tail_call_of(pure)(  #295 (line in Coconut source)
                testFailed("Benchmarks must not be run concurrently. Please pass -j1."))  #296 (line in Coconut source)
        low, high = (  #298 (line in Coconut source)
            1 - lookupOption(FailIfFaster, options).bound,  #299 (line in Coconut source)
            1 + lookupOption(FailIfSlower, options).bound)  #300 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda est: testPassed(show(WithLoHi(est, low, high))),  #308 (line in Coconut source)
            _measure_until(  #302 (line in Coconut source)
            lambda est: report(Progress(prettyEstimate(est), 0.0)),  #303 (line in Coconut source)
            lookupOption(TimeMode, options),  #304 (line in Coconut source)
            lookupOption(Timeout, options),  #305 (line in Coconut source)
            lookupOption(RelStDev, options),  #306 (line in Coconut source)
            self))  #307 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unBenchmarkable',))  #302 (line in Coconut source)

@do  #311 (line in Coconut source)
@_coconut_lazy_annotated  #312 (line in Coconut source)
async def _measure(mode: TimeMode, n: int, b: Benchmarkable) -> IO[int]:  #312 (line in Coconut source)
    """How long n iterations take."""  #313 (line in Coconut source)
    _gc.collect()  #314 (line in Coconut source)
    start = _clock(mode)  #315 (line in Coconut source)
    await b.unBenchmarkable(n)  #316 (line in Coconut source)
    return pure((_clock(mode) - start) * 1000)  #317 (line in Coconut source)



@_coconut_tco  #320 (line in Coconut source)
def _predict(t1: float, t2: float) -> Estimate:  #320 (line in Coconut source)
    """The time of an iteration, given the times of one and of two of them."""  #321 (line in Coconut source)
    # (the linear regression, through the origin)
    _coconut_where_t_0 = t1 / 5 + 2 * (t2 / 5)  #324 (line in Coconut source)


    #: how far off the clock can be
    return _coconut_tail_call_of(Estimate)(int(_coconut_where_t_0), int(_math.hypot(t1 - _coconut_where_t_0, t2 - 2 * _coconut_where_t_0)))  #322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_predict)  #320 (line in Coconut source)


_precision = 10**9  #328 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _predict_perturbed(t1: int, t2: int) -> Estimate:  #331 (line in Coconut source)
    """_predict, but with the worst standard deviation that the clock's precision allows."""  #332 (line in Coconut source)
    return _coconut_tail_call_of(Estimate)(_predict(t1, t2).estMean, max(  #333 (line in Coconut source)
        _predict(t1 - _precision, t2 + _precision).estStdev,  #334 (line in Coconut source)
        _predict(t1 + _precision, t2 - _precision).estStdev))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_predict_perturbed)  #331 (line in Coconut source)


if TYPE_CHECKING:  #339 (line in Coconut source)
    def _is_out_of_time(timeout: Timeout, so_far: int) -> bool:  #339 (line in Coconut source)
        """Whether running the next batch would take too long."""  #339 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #339 (line in Coconut source)
            if _coconut.isinstance(timeout, _coconut.unhandled_data_type(NoTimeout, 0)[0] or NoTimeout) or _coconut.isinstance(timeout, _coconut.unhandled_data_type(TimeoutAfter, 2)[0] or TimeoutAfter):  #339 (line in Coconut source)
                pass  #339 (line in Coconut source)
            else:  #339 (line in Coconut source)
                _coconut.match_must_be_total(timeout)  #339 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, NoTimeout, 'NoTimeout', 0)  # type: _coconut_matched_fields  #342 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TimeoutAfter, 'TimeoutAfter', 2)  # type: _coconut_matched_fields  #343 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NoTimeout, _coconut.typing.cast(NoTimeout, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #342 (line in Coconut source)
        if _coconut.is_instance(timeout, _coconut_case_instance_0):  #342 (line in Coconut source)
            return False  #342 (line in Coconut source)
        if _coconut.isinstance(timeout, TimeoutAfter):  #343 (line in Coconut source)
            micros = _coconut.data_fields_tuple(_coconut.fields_of(TimeoutAfter)(timeout))[0]  #343 (line in Coconut source)
            return so_far * 12 // (10 * 10**6) >= micros  #343 (line in Coconut source)


        raise _coconut.NotImplementedError  #339 (line in Coconut source)
else:  #339 (line in Coconut source)
    @_coconut_match_params('1 timeout, so_far', {"timeout": 'Timeout', "so_far": 'int', "return": 'bool'})  #339 (line in Coconut source)
    def _is_out_of_time(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #339 (line in Coconut source)
        """Whether running the next batch would take too long."""  #339 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #339 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #339 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #339 (line in Coconut source)
        if not _coconut_match_check_1:  #342 (line in Coconut source)
            if _coconut_match_args_len == 2:  #342 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoTimeout):  #342 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, NoTimeout, 'NoTimeout', 0)  # type: _coconut_matched_fields  #342 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_1 = True  #342 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #342 (line in Coconut source)
                        _coconut_match_check_1 = None  #342 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, NoTimeout, 'NoTimeout', 0, ())  #342 (line in Coconut source)
            if _coconut_match_check_1:  #342 (line in Coconut source)

                return False  #342 (line in Coconut source)

        if not _coconut_match_check_1:  #343 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("so_far" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #343 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("so_far")  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TimeoutAfter):  #343 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, TimeoutAfter, 'TimeoutAfter', 2)  # type: _coconut_matched_fields  #343 (line in Coconut source)
                    _coconut_match_set_name_so_far = _coconut_match_temp_7  #343 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #343 (line in Coconut source)
                        _coconut_match_set_name_micros = _coconut_match_temp_8[0]  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_1 = True  #343 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #343 (line in Coconut source)
                        _coconut_match_check_1 = None  #343 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, TimeoutAfter, 'TimeoutAfter', 2, ())  #343 (line in Coconut source)
            if _coconut_match_check_1:  #343 (line in Coconut source)
                micros = _coconut_match_set_name_micros  #343 (line in Coconut source)
                so_far = _coconut_match_set_name_so_far  #343 (line in Coconut source)

                return so_far * 12 // (10 * 10**6) >= micros  #343 (line in Coconut source)



        if not _coconut_match_check_1:  #339 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_out_of_time', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #339 (line in Coconut source)




@do  #346 (line in Coconut source)
@_coconut_lazy_annotated  #347 (line in Coconut source)
async def _measure_until(  #347 (line in Coconut source)
    report: _coconut.typing.Callable[[Estimate], IO[T.Any]],  #348 (line in Coconut source)
    mode: TimeMode,  #349 (line in Coconut source)
    timeout: Timeout,  #350 (line in Coconut source)
    target: RelStDev,  #351 (line in Coconut source)
    b: Benchmarkable  #352 (line in Coconut source)
    ) -> IO[Estimate]:  #353 (line in Coconut source)
    """Runs batches of twice as many iterations each time, until two of them are consistent."""  #354 (line in Coconut source)
    first = await _measure(mode, 1, b)  #355 (line in Coconut source)

    @do  #357 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "Estimate": lambda: not TYPE_CHECKING and Estimate})  #358 (line in Coconut source)
    async def go(n: int, t1: int, so_far: int) -> IO[Estimate]:  #358 (line in Coconut source)
        t2 = await _measure(mode, 2 * n, b)  #359 (line in Coconut source)
        batch = _predict_perturbed(t1, t2)  #360 (line in Coconut source)
        est = Estimate(batch.estMean // n, batch.estStdev // n)  #361 (line in Coconut source)
        await report(est)  #362 (line in Coconut source)
        is_exact = batch.estStdev < target.relStDev * batch.estMean  #363 (line in Coconut source)
        return (  #364 (line in Coconut source)
            pure(est)  #365 (line in Coconut source)
            if is_exact or _is_out_of_time(timeout, so_far + t1 + 3 * t2)  #366 (line in Coconut source)
            else go(2 * n, t2, so_far + t1))  #367 (line in Coconut source)


    return pure(Estimate(first, 0)) if target.relStDev == _math.inf else go(1, first, 0)  #370 (line in Coconut source)



@_coconut_tco  #373 (line in Coconut source)
def measureCpuTimeAndStDev(  #373 (line in Coconut source)
    timeout: Timeout,  #374 (line in Coconut source)
    target: RelStDev,  #375 (line in Coconut source)
    b: Benchmarkable  #376 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[float, float])]:  #377 (line in Coconut source)
    """
    measureCpuTimeAndStDev :: Timeout -> RelStDev -> Benchmarkable -> IO (Double, Double)
    -- in seconds
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #382 (line in Coconut source)
        lambda est: (est.estMean / 1e12, est.estStdev / 1e12),  #383 (line in Coconut source)
        _measure_until(lambda _: IO.__pure__(()), CpuTime(), timeout, target, b))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measureCpuTimeAndStDev)  #373 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def measureCpuTime(timeout: Timeout, target: RelStDev, b: Benchmarkable) -> IO[float]:  #387 (line in Coconut source)
    """
    measureCpuTime :: Timeout -> RelStDev -> Benchmarkable -> IO Double
    -- how long something takes, in seconds, without running it as a test:
    --  measureCpuTime(mkTimeout(10**6), RelStDev(0.05), nf(fibo, 10))
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), measureCpuTimeAndStDev(timeout, target, b))  #393 (line in Coconut source)


# What to run:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measureCpuTime)  #387 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #399 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #406 (line in Coconut source)
if TYPE_CHECKING:  #399 (line in Coconut source)
    class _coconut_data_fields_Env(_coconut.typing.Tuple['IO[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #399 (line in Coconut source)
        __match_args__ = ('getEnv',)  #399 (line in Coconut source)
        def __new__(cls, getEnv: 'IO[_coconut_typevar_A_0]'):  #399 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #399 (line in Coconut source)
        @_coconut.property  #399 (line in Coconut source)
        def getEnv(self) -> 'IO[_coconut_typevar_A_0]':  #399 (line in Coconut source)
            raise _coconut.NotImplementedError()  #399 (line in Coconut source)
else:  #399 (line in Coconut source)
    class _coconut_data_fields_Env(_coconut.NamedTuple("Env", [("getEnv", 'IO[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #399 (line in Coconut source)
        __slots__ = ()  #399 (line in Coconut source)
class Env(_coconut_data_fields_Env[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #399 (line in Coconut source)
    """
    What env gives its function: an environment that doesn't exist until its
    benchmarks are run, for nf and the others to be given as the argument. fmap
    gets something out of it.
    """  #404 (line in Coconut source)

    __slots__ = ()  #399 (line in Coconut source)
    _coconut_is_data = True  #399 (line in Coconut source)
    __match_args__ = ('getEnv',)  #399 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #399 (line in Coconut source)
    def __eq__(self, other):  #399 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #399 (line in Coconut source)
    def __hash__(self):  #399 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #399 (line in Coconut source)
    if not TYPE_CHECKING:  #399 (line in Coconut source)
        getEnv: IO[_coconut_typevar_A_0]  #399 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #399 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #399 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #399 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #399 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #399 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getEnv,) = _coconut.data_field_getters(1)  #399 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #399 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Env[_coconut_typevar_B_0]:  #406 (line in Coconut source)
        # (pyright takes the B of IO's fmap for another type than this one)
        return Env(T.cast(T.Any, fmap(func, self.getEnv)))  #408 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getEnv',))  #408 (line in Coconut source)

if TYPE_CHECKING:  #411 (line in Coconut source)
    @_coconut_tco  #411 (line in Coconut source)
    def _with_argument(func: _coconut.typing.Callable[[T.Any], Benchmarkable], x: T.Any) -> Benchmarkable:  #411 (line in Coconut source)
        """Benchmarks something that needs an argument, which might be in an Env."""  #411 (line in Coconut source)

        if _coconut.isinstance(x, Env):  #414 (line in Coconut source)
            io = x.getEnv  #414 (line in Coconut source)
            return Benchmarkable(lambda n: (bind)(io, (lambda x: func(x).unBenchmarkable(n))))  #414 (line in Coconut source)
        return func(x)  #415 (line in Coconut source)


else:  #411 (line in Coconut source)
    @_coconut_tco  #411 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[T.Any], Benchmarkable]', "x": 'T.Any', "return": 'Benchmarkable'})  #411 (line in Coconut source)
    def _with_argument(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #411 (line in Coconut source)
        """Benchmarks something that needs an argument, which might be in an Env."""  #411 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #411 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #411 (line in Coconut source)
        if not _coconut_match_check_2:  #414 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #414 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #414 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #414 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Env):  #414 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Env and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Env, 'Env', 1)  #414 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #414 (line in Coconut source)
                        _coconut_match_set_name_io = _coconut_match_temp_10[0]  #414 (line in Coconut source)
                        if not _coconut_match_kwargs:  #414 (line in Coconut source)
                            _coconut_match_check_2 = True  #414 (line in Coconut source)
            if _coconut_match_check_2:  #414 (line in Coconut source)
                func = _coconut_match_set_name_func  #414 (line in Coconut source)
                io = _coconut_match_set_name_io  #414 (line in Coconut source)

                return Benchmarkable(lambda n: (bind)(io, (lambda x: func(x).unBenchmarkable(n))))  #414 (line in Coconut source)

        if not _coconut_match_check_2:  #415 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #415 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #415 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #415 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #415 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #415 (line in Coconut source)
                if not _coconut_match_kwargs:  #415 (line in Coconut source)
                    _coconut_match_check_2 = True  #415 (line in Coconut source)
            if _coconut_match_check_2:  #415 (line in Coconut source)
                func = _coconut_match_set_name_func  #415 (line in Coconut source)
                x = _coconut_match_set_name_x  #415 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #415 (line in Coconut source)



        if _coconut_match_check_2 is False:  #411 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_argument', _coconut_match_args, _coconut_match_kwargs)  #411 (line in Coconut source)




def _of_function(func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], Benchmarkable]):  #418 (line in Coconut source)
    return lambda x: Benchmarkable(  #419 (line in Coconut source)
        lambda n: IO(lambda: consume(map(func, _it.repeat(x, n)))))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_function)  #418 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def nf(func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], x: _coconut.typing.Union[_coconut_typevar_A_1, Env[_coconut_typevar_A_1]]) -> Benchmarkable:  #424 (line in Coconut source)
    """
    nf :: NFData b => (a -> b) -> a -> Benchmarkable
    -- func(x), and evaluating all of what it returns (see Control.DeepSeq)
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(_of_function(_coconut_base_compose(func, (rnf, 0, False))), x)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nf)  #424 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #432 (line in Coconut source)

@_coconut_tco  #436 (line in Coconut source)
def whnf(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], x: _coconut.typing.Union[_coconut_typevar_A_2, Env[_coconut_typevar_A_2]]) -> Benchmarkable:  #432 (line in Coconut source)
    """
    whnf :: (a -> b) -> a -> Benchmarkable
    -- only func(x), which might return something lazy
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(_of_function(func), x)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnf)  #432 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def nfIO(io: IO[T.Any]) -> Benchmarkable:  #440 (line in Coconut source)
    """
    nfIO :: NFData a => IO a -> Benchmarkable
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(whnfIO)((fmap)(rnf, io))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfIO)  #440 (line in Coconut source)


def whnfIO(io: IO[T.Any]) -> Benchmarkable:  #447 (line in Coconut source)
    """
    whnfIO :: IO a -> Benchmarkable
    """  #450 (line in Coconut source)
    return Benchmarkable(lambda n: replicateM_(n, io))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnfIO)  #447 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #454 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def nfAppIO(func: _coconut.typing.Callable[[_coconut_typevar_A_3], IO[T.Any]], x: _coconut.typing.Union[_coconut_typevar_A_3, Env[_coconut_typevar_A_3]]) -> Benchmarkable:  #454 (line in Coconut source)
    """
    nfAppIO :: NFData b => (a -> IO b) -> a -> Benchmarkable
    -- nfIO(func(x)), calling func each time
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(lambda x: nfIO((bind)(IO.__pure__(x), func)), x)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfAppIO)  #454 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #462 (line in Coconut source)

@_coconut_tco  #465 (line in Coconut source)
def whnfAppIO(func: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[T.Any]], x: _coconut.typing.Union[_coconut_typevar_A_4, Env[_coconut_typevar_A_4]]) -> Benchmarkable:  #462 (line in Coconut source)
    """
    whnfAppIO :: (a -> IO b) -> a -> Benchmarkable
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(lambda x: whnfIO((bind)(IO.__pure__(x), func)), x)  #466 (line in Coconut source)


# Trees:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnfAppIO)  #462 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def bench(name: str, b: Benchmarkable) -> Benchmark:  #472 (line in Coconut source)
    """
    bench :: String -> Benchmarkable -> Benchmark
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, b)  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bench)  #472 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def bgroup(name: str, benchmarks: _coconut.typing.Iterable[Benchmark]) -> Benchmark:  #479 (line in Coconut source)
    """
    bgroup :: String -> [Benchmark] -> Benchmark
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(testGroup)(name, benchmarks)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgroup)  #479 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #486 (line in Coconut source)

@_coconut_tco  #496 (line in Coconut source)
def env(setup: IO[_coconut_typevar_A_5], func: _coconut.typing.Callable[[Env[_coconut_typevar_A_5]], Benchmark]) -> Benchmark:  #486 (line in Coconut source)
    """
    env :: NFData env => IO env -> (env -> Benchmark) -> Benchmark
    -- benchmarks that need something that shouldn't be timed. func is given
    --  an Env (a lazy pattern, in Haskell), to pass to nf and the like:

        env(readFile("words"), words => bgroup("words", [
            bench("sort", nf(sorted, words)),
            bench("length", nf(len, words)),
        ]))
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(envWithCleanup)(setup, lambda _: IO.__pure__(()), func)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(env)  #486 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #500 (line in Coconut source)

@_coconut_tco  #507 (line in Coconut source)
def envWithCleanup(  #500 (line in Coconut source)
    setup: IO[_coconut_typevar_A_6],  #501 (line in Coconut source)
    cleanup: _coconut.typing.Callable[[_coconut_typevar_A_6], IO[T.Any]],  #502 (line in Coconut source)
    func: _coconut.typing.Callable[[Env[_coconut_typevar_A_6]], Benchmark]  #503 (line in Coconut source)
    ) -> Benchmark:  #504 (line in Coconut source)
    """
    envWithCleanup :: NFData env => IO env -> (env -> IO a) -> (env -> Benchmark) -> Benchmark
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(withResource)((fmap)(force, setup), cleanup, _coconut_base_compose(Env, (func, 0, False)))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envWithCleanup)  #500 (line in Coconut source)


_bcompare_prefix = "tasty-bench"  #511 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def bcompare(pattern: str, benchmark: Benchmark) -> Benchmark:  #514 (line in Coconut source)
    """
    bcompare :: String -> Benchmark -> Benchmark
    -- also shows how many times slower it is than the benchmark that a pattern
    --  selects (such as its name; see Test.Tasty.Patterns)
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(bcompareWithin)(-_math.inf, _math.inf, pattern, benchmark)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcompare)  #514 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def bcompareWithin(  #523 (line in Coconut source)
    low: float,  #524 (line in Coconut source)
    high: float,  #525 (line in Coconut source)
    pattern: str,  #526 (line in Coconut source)
    benchmark: Benchmark  #527 (line in Coconut source)
    ) -> Benchmark:  #528 (line in Coconut source)
    """
    bcompareWithin :: Double -> Double -> String -> Benchmark -> Benchmark
    -- bcompare, failing unless it takes from low to high times as long:
    --  bcompareWithin(2, 3, "first", ...) has to be two or three times slower
    """  #533 (line in Coconut source)
    _coconut_case_match_to_0 = parseExpr(pattern)  #534 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #535 (line in Coconut source)
    if TYPE_CHECKING:  #535 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #535 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #535 (line in Coconut source)
        e = _coconut_sentinel  #535 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #535 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #535 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #535 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_13[0]  #535 (line in Coconut source)
            _coconut_case_match_check_0 = True  #535 (line in Coconut source)
    if _coconut_case_match_check_0:  #535 (line in Coconut source)
        e = _coconut_match_set_name_e  #535 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #535 (line in Coconut source)
        return _coconut_tail_call_of(after_)(  #535 (line in Coconut source)
            AllSucceed(),  #536 (line in Coconut source)
            And(StringLit(f"{_bcompare_prefix} {low} {high}"), e),  #537 (line in Coconut source)
            benchmark)  #538 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #540 (line in Coconut source)
        if TYPE_CHECKING:  #540 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #540 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #540 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #540 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #540 (line in Coconut source)
                _coconut_case_match_check_0 = True  #540 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #540 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"Could not parse bcompare pattern {pattern}")  #540 (line in Coconut source)


    # Finding benchmarks:


    if _coconut_case_match_check_0 is False:  #534 (line in Coconut source)
        if TYPE_CHECKING:  #534 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #534 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #534 (line in Coconut source)
                _coconut.match_already_handled()  #534 (line in Coconut source)
            else:  #534 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #534 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #534 (line in Coconut source)

    raise _coconut_MatchError('match parseExpr(pattern):', _coconut_case_match_to_0)  #534 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcompareWithin)  #523 (line in Coconut source)


def locateBenchmark(path: _coconut.typing.Sequence[str]) -> Expr:  #546 (line in Coconut source)
    """
    locateBenchmark :: [String] -> Expr
    -- what selects the benchmark with a name and those of the groups it's in,
    --  from the inside out: bcompare(printAwkExpr(locateBenchmark(path)), ...)
    """  #551 (line in Coconut source)
    return reduce(  #552 (line in Coconut source)
        And, [  #553 (line in Coconut source)
            EQ(Field(Sub(NF(), IntLit(i))), StringLit(name))  #555 (line in Coconut source)
            for i, name in enumerate(path)  #556 (line in Coconut source)
        ] or [IntLit(1),])  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locateBenchmark)  #546 (line in Coconut source)


if TYPE_CHECKING:  #561 (line in Coconut source)
    @_coconut_tco  #561 (line in Coconut source)
    def mapLeafBenchmarks(func: _coconut.typing.Callable[[_coconut.typing.Sequence[str], Benchmark], Benchmark], tree: Benchmark, path: _coconut.typing.Sequence[str]=_coconut.typing.cast(_coconut.typing.Any, ...)) -> Benchmark:  #561 (line in Coconut source)
        """
    mapLeafBenchmarks :: ([String] -> Benchmark -> Benchmark) -> Benchmark -> Benchmark
    -- changes each bench, given its name and those of its groups, from the
    --  inside out, such as to bcompare them all with those of another group
    """  #561 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #561 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(SingleTest, 2)[0] or SingleTest) or _coconut.isinstance(tree, _coconut.unhandled_data_type(TestGroup, 2)[0] or TestGroup) or _coconut.isinstance(tree, _coconut.unhandled_data_type(PlusTestOptions, 2)[0] or PlusTestOptions) or _coconut.isinstance(tree, _coconut.unhandled_data_type(WithResource, 2)[0] or WithResource) or _coconut.isinstance(tree, _coconut.unhandled_data_type(AskOptions, 1)[0] or AskOptions) or _coconut.isinstance(tree, _coconut.unhandled_data_type(After, 3)[0] or After):  #561 (line in Coconut source)
                pass  #561 (line in Coconut source)
            else:  #561 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #561 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SingleTest, 'SingleTest', 2)  # type: _coconut_matched_fields  #572 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TestGroup, 'TestGroup', 2)  # type: _coconut_matched_fields  #573 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PlusTestOptions, 'PlusTestOptions', 2)  # type: _coconut_matched_fields  #575 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, WithResource, 'WithResource', 2)  # type: _coconut_matched_fields  #578 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, AskOptions, 'AskOptions', 1)  # type: _coconut_matched_fields  #581 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, After, 'After', 3)  # type: _coconut_matched_fields  #584 (line in Coconut source)
        if _coconut.isinstance(tree, SingleTest):  #572 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(SingleTest)(tree))[0]  #572 (line in Coconut source)
            leaf = tree  #572 (line in Coconut source)
            return func([_coconut_case_name_0, *path], leaf)  #572 (line in Coconut source)
        if _coconut.isinstance(tree, TestGroup):  #573 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(TestGroup)(tree))[0]  #573 (line in Coconut source)
            trees = _coconut.data_fields_tuple(_coconut.fields_of(TestGroup)(tree))[1]  #573 (line in Coconut source)
            return TestGroup(_coconut_case_name_1, [mapLeafBenchmarks(func, tree, [_coconut_case_name_1, *path]) for tree in trees])  #574 (line in Coconut source)
        if _coconut.isinstance(tree, PlusTestOptions):  #575 (line in Coconut source)
            change = _coconut.data_fields_tuple(_coconut.fields_of(PlusTestOptions)(tree))[0]  #575 (line in Coconut source)
            _coconut_case_tree_0 = _coconut.data_fields_tuple(_coconut.fields_of(PlusTestOptions)(tree))[1]  #575 (line in Coconut source)
            return PlusTestOptions(  #575 (line in Coconut source)
                change, mapLeafBenchmarks(func, _coconut_case_tree_0, path))  #576 (line in Coconut source)
        if _coconut.isinstance(tree, WithResource):  #578 (line in Coconut source)
            spec = _coconut.data_fields_tuple(_coconut.fields_of(WithResource)(tree))[0]  #578 (line in Coconut source)
            _coconut_case_tree_1 = _coconut.data_fields_tuple(_coconut.fields_of(WithResource)(tree))[1]  #578 (line in Coconut source)
            return WithResource(spec,  #578 (line in Coconut source)
                _coconut_base_compose(_coconut_case_tree_1, (_coconut_complex_partial(mapLeafBenchmarks, {0: func, 2: path}, 3, ()), 0, False)))  #579 (line in Coconut source)
        if _coconut.isinstance(tree, AskOptions):  #581 (line in Coconut source)
            _coconut_case_tree_2 = _coconut.data_fields_tuple(_coconut.fields_of(AskOptions)(tree))[0]  #581 (line in Coconut source)
            return AskOptions(  #581 (line in Coconut source)
                _coconut_base_compose(_coconut_case_tree_2, (_coconut_complex_partial(mapLeafBenchmarks, {0: func, 2: path}, 3, ()), 0, False)))  #582 (line in Coconut source)
        if _coconut.isinstance(tree, After):  #584 (line in Coconut source)
            dependency = _coconut.data_fields_tuple(_coconut.fields_of(After)(tree))[0]  #584 (line in Coconut source)
            pattern = _coconut.data_fields_tuple(_coconut.fields_of(After)(tree))[1]  #584 (line in Coconut source)
            _coconut_case_tree_3 = _coconut.data_fields_tuple(_coconut.fields_of(After)(tree))[2]  #584 (line in Coconut source)
            return After(dependency, pattern, mapLeafBenchmarks(func, _coconut_case_tree_3, path))  #585 (line in Coconut source)


        raise _coconut.NotImplementedError  #561 (line in Coconut source)
else:  #561 (line in Coconut source)
    @_coconut_tco  #561 (line in Coconut source)
    @_coconut_match_params('2 func, tree, path=()', {"func": '_coconut.typing.Callable[[_coconut.typing.Sequence[str], Benchmark], Benchmark]', "tree": 'Benchmark', "path": '_coconut.typing.Sequence[str]', "return": 'Benchmark'})  #561 (line in Coconut source)
    def mapLeafBenchmarks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #561 (line in Coconut source)
        """
    mapLeafBenchmarks :: ([String] -> Benchmark -> Benchmark) -> Benchmark -> Benchmark
    -- changes each bench, given its name and those of its groups, from the
    --  inside out, such as to bcompare them all with those of another group
    """  #561 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #561 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #561 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #561 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #561 (line in Coconut source)
        if not _coconut_match_check_3:  #572 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #572 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #572 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #572 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #572 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #572 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, SingleTest):  #572 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_15  #572 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_temp_16  #572 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, SingleTest, 'SingleTest', 2)  # type: _coconut_matched_fields  #572 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #572 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_18[0]  #572 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_17 is _coconut_sentinel:  #572 (line in Coconut source)
                            _coconut_match_temp_17 = ()  #572 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_17  #572 (line in Coconut source)
                        if not _coconut_match_kwargs:  #572 (line in Coconut source)
                            _coconut_match_check_3 = True  #572 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #572 (line in Coconut source)
                        _coconut_match_check_3 = None  #572 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, SingleTest, 'SingleTest', 2, ())  #572 (line in Coconut source)
            if _coconut_match_check_3:  #572 (line in Coconut source)
                func = _coconut_match_set_name_func  #572 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #572 (line in Coconut source)
                name = _coconut_match_set_name_name  #572 (line in Coconut source)
                path = _coconut_match_set_name_path  #572 (line in Coconut source)

                return _coconut_tail_call_of(func)([name, *path], leaf)  #572 (line in Coconut source)

        if not _coconut_match_check_3:  #573 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #573 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #573 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #573 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #573 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #573 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, TestGroup):  #573 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, TestGroup, 'TestGroup', 2)  # type: _coconut_matched_fields  #573 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #573 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_21[0]  #573 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_21[1]  #573 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_20 is _coconut_sentinel:  #573 (line in Coconut source)
                            _coconut_match_temp_20 = ()  #573 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_20  #573 (line in Coconut source)
                        if not _coconut_match_kwargs:  #573 (line in Coconut source)
                            _coconut_match_check_3 = True  #573 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #573 (line in Coconut source)
                        _coconut_match_check_3 = None  #573 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, TestGroup, 'TestGroup', 2, ())  #573 (line in Coconut source)
            if _coconut_match_check_3:  #573 (line in Coconut source)
                func = _coconut_match_set_name_func  #573 (line in Coconut source)
                name = _coconut_match_set_name_name  #573 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #573 (line in Coconut source)
                path = _coconut_match_set_name_path  #573 (line in Coconut source)

                return _coconut_tail_call_of(TestGroup)(name, [mapLeafBenchmarks(func, tree, [name, *path]) for tree in trees])  #574 (line in Coconut source)

        if not _coconut_match_check_3:  #575 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #575 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #575 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #575 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #575 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #575 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, PlusTestOptions):  #575 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, PlusTestOptions, 'PlusTestOptions', 2)  # type: _coconut_matched_fields  #575 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #575 (line in Coconut source)
                        _coconut_match_set_name_change = _coconut_match_temp_24[0]  #575 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_24[1]  #575 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_sentinel:  #575 (line in Coconut source)
                            _coconut_match_temp_23 = ()  #575 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_23  #575 (line in Coconut source)
                        if not _coconut_match_kwargs:  #575 (line in Coconut source)
                            _coconut_match_check_3 = True  #575 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #575 (line in Coconut source)
                        _coconut_match_check_3 = None  #575 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, PlusTestOptions, 'PlusTestOptions', 2, ())  #575 (line in Coconut source)
            if _coconut_match_check_3:  #575 (line in Coconut source)
                func = _coconut_match_set_name_func  #575 (line in Coconut source)
                change = _coconut_match_set_name_change  #575 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #575 (line in Coconut source)
                path = _coconut_match_set_name_path  #575 (line in Coconut source)

                return _coconut_tail_call_of(PlusTestOptions)(  #575 (line in Coconut source)
                    change, mapLeafBenchmarks(func, tree, path))  #576 (line in Coconut source)

        if not _coconut_match_check_3:  #578 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #578 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #578 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #578 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #578 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #578 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, WithResource):  #578 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, WithResource, 'WithResource', 2)  # type: _coconut_matched_fields  #578 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #578 (line in Coconut source)
                        _coconut_match_set_name_spec = _coconut_match_temp_27[0]  #578 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_27[1]  #578 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_sentinel:  #578 (line in Coconut source)
                            _coconut_match_temp_26 = ()  #578 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_26  #578 (line in Coconut source)
                        if not _coconut_match_kwargs:  #578 (line in Coconut source)
                            _coconut_match_check_3 = True  #578 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #578 (line in Coconut source)
                        _coconut_match_check_3 = None  #578 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_25, WithResource, 'WithResource', 2, ())  #578 (line in Coconut source)
            if _coconut_match_check_3:  #578 (line in Coconut source)
                func = _coconut_match_set_name_func  #578 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #578 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #578 (line in Coconut source)
                path = _coconut_match_set_name_path  #578 (line in Coconut source)

                return _coconut_tail_call_of(WithResource)(spec, _coconut_base_compose(tree,  #578 (line in Coconut source)
                    (_coconut_complex_partial(mapLeafBenchmarks, {0: func, 2: path}, 3, ()), 0, False)))  #579 (line in Coconut source)

        if not _coconut_match_check_3:  #581 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #581 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #581 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #581 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #581 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #581 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, AskOptions):  #581 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, AskOptions, 'AskOptions', 1)  # type: _coconut_matched_fields  #581 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #581 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_30[0]  #581 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_sentinel:  #581 (line in Coconut source)
                            _coconut_match_temp_29 = ()  #581 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_29  #581 (line in Coconut source)
                        if not _coconut_match_kwargs:  #581 (line in Coconut source)
                            _coconut_match_check_3 = True  #581 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #581 (line in Coconut source)
                        _coconut_match_check_3 = None  #581 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, AskOptions, 'AskOptions', 1, ())  #581 (line in Coconut source)
            if _coconut_match_check_3:  #581 (line in Coconut source)
                func = _coconut_match_set_name_func  #581 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #581 (line in Coconut source)
                path = _coconut_match_set_name_path  #581 (line in Coconut source)

                return _coconut_tail_call_of(AskOptions)(_coconut_base_compose(tree,  #581 (line in Coconut source)
                    (_coconut_complex_partial(mapLeafBenchmarks, {0: func, 2: path}, 3, ()), 0, False)))  #582 (line in Coconut source)

        if not _coconut_match_check_3:  #584 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #584 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #584 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #584 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #584 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #584 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, After):  #584 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, After, 'After', 3)  # type: _coconut_matched_fields  #584 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #584 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_33[0]  #584 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_33[1]  #584 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_33[2]  #584 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_32 is _coconut_sentinel:  #584 (line in Coconut source)
                            _coconut_match_temp_32 = ()  #584 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_32  #584 (line in Coconut source)
                        if not _coconut_match_kwargs:  #584 (line in Coconut source)
                            _coconut_match_check_3 = True  #584 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #584 (line in Coconut source)
                        _coconut_match_check_3 = None  #584 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, After, 'After', 3, ())  #584 (line in Coconut source)
            if _coconut_match_check_3:  #584 (line in Coconut source)
                func = _coconut_match_set_name_func  #584 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #584 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #584 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #584 (line in Coconut source)
                path = _coconut_match_set_name_path  #584 (line in Coconut source)

                return _coconut_tail_call_of(After)(dependency, pattern, mapLeafBenchmarks(func, tree, path))  #585 (line in Coconut source)



        if not _coconut_match_check_3:  #561 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapLeafBenchmarks', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #561 (line in Coconut source)




class _Leaf(_coconut.NamedTuple("_Leaf", [("path", 'Path'), ("baseline", 'Maybe[(_coconut.typing.Tuple[float, float, Expr])]')])):  #588 (line in Coconut source)
    """A benchmark, and what bcompare compares it with."""  #589 (line in Coconut source)


    __slots__ = ()  #588 (line in Coconut source)
    _coconut_is_data = True  #588 (line in Coconut source)
    __match_args__ = ('path', 'baseline')  #588 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #588 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #588 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #588 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #588 (line in Coconut source)
    def __eq__(self, other):  #588 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #588 (line in Coconut source)
    def __hash__(self):  #588 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #588 (line in Coconut source)
    if not TYPE_CHECKING:  #588 (line in Coconut source)
        path: Path  #588 (line in Coconut source)
        baseline: Maybe[(_coconut.typing.Tuple[float, float, Expr])]  #588 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #588 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #588 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #588 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #588 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #588 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, baseline,) = _coconut.data_field_getters(2)  #588 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #588 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'baseline'))  #588 (line in Coconut source)

@_coconut_tco  #592 (line in Coconut source)
def _leaves(options: OptionSet, tree: Benchmark) -> T.List[_Leaf]:  #592 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0)([], trivialFold._replace(  #593 (line in Coconut source)
        foldSingle=lambda _options, name, _test: [_Leaf((name,), nothing),],  #594 (line in Coconut source)
        foldGroup=lambda _options, group, leaves: [  #595 (line in Coconut source)
            leaf._replace(path=(group, *leaf.path)) for leaf in flatten(leaves)],  #596 (line in Coconut source)
        foldAfter=lambda _options, _dependency, pattern, leaves: _compared(pattern, leaves))  #598 (line in Coconut source)
        , options, tree)  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #592 (line in Coconut source)


if TYPE_CHECKING:  #602 (line in Coconut source)
    def _compared(pattern: Expr, leaves: T.List[_Leaf]) -> T.List[_Leaf]:  #602 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, And, 'And', 2)  # type: _coconut_matched_fields  #604 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #604 (line in Coconut source)
        if _coconut.isinstance(pattern, And) and _coconut.bool():  #605 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(And)(pattern))[0]  #605 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, StringLit)  #605 (line in Coconut source)
            bounds = _coconut.data_fields_tuple(_coconut.fields_of(StringLit)(_coconut_case_item_0))[0]  #605 (line in Coconut source)
            _coconut_case_pattern_0 = _coconut.data_fields_tuple(_coconut.fields_of(And)(pattern))[1]  #605 (line in Coconut source)
            if bounds.startswith(_bcompare_prefix):  #607 (line in Coconut source)
                return [  #609 (line in Coconut source)
                    leaf._replace(baseline=Just((*map(float, bounds.split()[1:]), _coconut_case_pattern_0)))  #610 (line in Coconut source)
                    for leaf in leaves]  #611 (line in Coconut source)
        return leaves  #613 (line in Coconut source)


# Results:


else:  #602 (line in Coconut source)
    @_coconut_match_params('1 pattern, leaves', {"pattern": 'Expr', "leaves": 'T.List[_Leaf]', "return": 'T.List[_Leaf]'})  #602 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #602 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #602 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #602 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #602 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #602 (line in Coconut source)
        if not _coconut_match_check_4:  #604 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #604 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("leaves" in _coconut_match_kwargs)):  #604 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #604 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaves")  #604 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, And):  #604 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, And, 'And', 2)  # type: _coconut_matched_fields  #604 (line in Coconut source)
                    _coconut_match_set_name_leaves = _coconut_match_temp_35  #604 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #604 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36[0]  #604 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_36[1]  #604 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_37, StringLit):  #604 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #604 (line in Coconut source)
                            if _coconut_match_temp_38 is not None:  #604 (line in Coconut source)
                                _coconut_match_set_name_bounds = _coconut_match_temp_38[0]  #604 (line in Coconut source)
                                if not _coconut_match_kwargs:  #604 (line in Coconut source)
                                    _coconut_match_check_4 = True  #604 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #604 (line in Coconut source)
                                _coconut_match_check_4 = None  #604 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_37, StringLit, 'StringLit', 1, ())  #604 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #604 (line in Coconut source)
                        _coconut_match_check_4 = None  #604 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_34, And, 'And', 2, ())  #604 (line in Coconut source)
            if _coconut_match_check_4:  #604 (line in Coconut source)
                bounds = _coconut_match_set_name_bounds  #604 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #604 (line in Coconut source)
                leaves = _coconut_match_set_name_leaves  #604 (line in Coconut source)
                if bounds.startswith(_bcompare_prefix):  #607 (line in Coconut source)

                    return [leaf._replace(baseline=Just((*map(float, bounds.split()[1:]), pattern)))  #610 (line in Coconut source)
                        for leaf in leaves]  #611 (line in Coconut source)
                else:  #607 (line in Coconut source)
                    _coconut_match_check_4 = False  #604 (line in Coconut source)

        if not _coconut_match_check_4:  #613 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #613 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("leaves" in _coconut_match_kwargs)):  #613 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaves")  #613 (line in Coconut source)
                _coconut_match_set_name_leaves = _coconut_match_temp_39  #613 (line in Coconut source)
                if not _coconut_match_kwargs:  #613 (line in Coconut source)
                    _coconut_match_check_4 = True  #613 (line in Coconut source)
            if _coconut_match_check_4:  #613 (line in Coconut source)
                leaves = _coconut_match_set_name_leaves  #613 (line in Coconut source)

                return leaves  #613 (line in Coconut source)






        if not _coconut_match_check_4:  #602 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compared', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #602 (line in Coconut source)




@_coconut_tco  #619 (line in Coconut source)
def _estimated(result: Result) -> Maybe[WithLoHi]:  #619 (line in Coconut source)
    """What a benchmark found, unless it's another kind of test, or it failed."""  #620 (line in Coconut source)
    return _coconut_tail_call_of(readMaybe)(result.resultDescription, WithLoHi)  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_estimated)  #619 (line in Coconut source)


_wait_for: _coconut.typing.Callable[[TVar[T.Any]], STM[Result]] = lambda status: (  #624 (line in Coconut source)
    (bind)(  #626 (line in Coconut source)
    readTVar(status),  #625 (line in Coconut source)
    (lambda s: STM.__pure__(s.result) if (isinstance)(s, Done) else retry)))  #626 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #624 (line in Coconut source)


def _units(t: float) -> (_coconut.typing.Tuple[float, str]):  #630 (line in Coconut source)
    """A number of picoseconds in a unit that makes it less than 1000 (995, since it will be rounded)."""  #631 (line in Coconut source)
    return next((  #632 (line in Coconut source)
            (t / size, unit)  #634 (line in Coconut source)
            for size, unit in [(1, "ps"), (1e3, "ns"), (1e6, "μs"), (1e9, "ms")]  #635 (line in Coconut source)
            if t < 995 * size),  #636 (line in Coconut source)
        (t / 1e12, "s"))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_units)  #630 (line in Coconut source)


def _show_time(t: float) -> str:  #642 (line in Coconut source)
    """In four characters, and a unit: 9.52 μs."""  #643 (line in Coconut source)
    _coconut_where_n_0, _coconut_where_unit_0 = _units(t)  #647 (line in Coconut source)


    return f"{_coconut_where_n_0:4.3f} s" if _coconut_where_unit_0 == "s" else f"{_coconut_where_n_0:4.2f} {_coconut_where_unit_0}" if _coconut_where_n_0 < 9.95 and _coconut_where_unit_0 != "ps" else (  #644 (line in Coconut source)
        f"{_coconut_where_n_0:4.1f} {_coconut_where_unit_0}" if _coconut_where_n_0 < 99.5 and _coconut_where_unit_0 != "ps" else f"{_coconut_where_n_0:3.0f}  {_coconut_where_unit_0}")  #645 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_time)  #642 (line in Coconut source)


def _show_deviation(t: float) -> str:  #650 (line in Coconut source)
    """In three characters, and a unit: 410 ns."""  #651 (line in Coconut source)
    _coconut_where_n_1, _coconut_where_unit_1 = _units(t)  #659 (line in Coconut source)


    return (  #652 (line in Coconut source)
        f"{_coconut_where_n_1:4.2f} s"  #653 (line in Coconut source)
        if _coconut_where_unit_1 == "s"  #654 (line in Coconut source)
        else f"{_coconut_where_n_1:3.1f} {_coconut_where_unit_1}"  #655 (line in Coconut source)
        if _coconut_where_n_1 < 9.95 and _coconut_where_unit_1 != "ps"  #656 (line in Coconut source)
        else f"{_coconut_where_n_1:3.0f} {_coconut_where_unit_1}")  #657 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_deviation)  #650 (line in Coconut source)


def prettyEstimate(est: Estimate) -> str:  #662 (line in Coconut source)
    """
    prettyEstimate :: Estimate -> String
    -- such as "9.52 μs ± 410 ns", which is two standard deviations either way
    """  #666 (line in Coconut source)
    return _show_time(est.estMean) + (  #667 (line in Coconut source)
        " ± " + _show_deviation(2 * est.estStdev) if est.estStdev else "")  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyEstimate)  #662 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def _described(  #672 (line in Coconut source)
    baseline: _Baseline,  #673 (line in Coconut source)
    name: str,  #674 (line in Coconut source)
    compared: Maybe[(_coconut.typing.Tuple[float, float, Result])],  #675 (line in Coconut source)
    result: Result  #676 (line in Coconut source)
    ) -> Result:  #677 (line in Coconut source)
    """A benchmark's result as it should be shown, and failed if it's too fast or slow."""  #678 (line in Coconut source)
    _coconut_case_match_to_1 = _estimated(result)  #679 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #680 (line in Coconut source)
    if TYPE_CHECKING:  #680 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #680 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #680 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #680 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #680 (line in Coconut source)
            _coconut_case_match_check_1 = True  #680 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #680 (line in Coconut source)
        return result  #681 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #682 (line in Coconut source)
        if TYPE_CHECKING:  #682 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #682 (line in Coconut source)
            _coconut_match_set_name_est = _coconut_sentinel  #682 (line in Coconut source)
            _coconut_match_set_name_low = _coconut_sentinel  #682 (line in Coconut source)
            _coconut_match_set_name_high = _coconut_sentinel  #682 (line in Coconut source)
            est = _coconut_sentinel  #682 (line in Coconut source)
            low = _coconut_sentinel  #682 (line in Coconut source)
            high = _coconut_sentinel  #682 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #682 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #682 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #682 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_temp_41[0]  #682 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, WithLoHi):  #682 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, WithLoHi, 'WithLoHi', 3)  #682 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #682 (line in Coconut source)
                        _coconut_match_set_name_est = _coconut_match_temp_43[0]  #682 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_43[1]  #682 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_43[2]  #682 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #682 (line in Coconut source)
        if _coconut_case_match_check_1:  #682 (line in Coconut source)
            est = _coconut_match_set_name_est  #682 (line in Coconut source)
            low = _coconut_match_set_name_low  #682 (line in Coconut source)
            high = _coconut_match_set_name_high  #682 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #682 (line in Coconut source)
            slowdown = (lambda old: None if old is None else _slowdown(  #683 (line in Coconut source)
                est, *old))(  #684 (line in Coconut source)
                baseline.get(name))  #683 (line in Coconut source)
            if TYPE_CHECKING:  #686 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_ratio(est, lo, hi, other)) for [lo, hi, other] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #688 (line in Coconut source)
            else:  #686 (line in Coconut source)
                @_coconut_tco  #686 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #686 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #686 (line in Coconut source)
                    if TYPE_CHECKING:  #686 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_sentinel  #686 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_sentinel  #686 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_sentinel  #686 (line in Coconut source)
                        lo = _coconut_sentinel  #686 (line in Coconut source)
                        hi = _coconut_sentinel  #686 (line in Coconut source)
                        other = _coconut_sentinel  #686 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #686 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #686 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #686 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((lo, hi, other))', _coconut_match_args, _coconut_match_kwargs)  #686 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #686 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 3)):  #686 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((lo, hi, other))', _coconut_match_args, _coconut_match_kwargs)  #686 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_44[0]  #686 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_44[1]  #686 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_44[2]  #686 (line in Coconut source)
                    if _coconut_match_kwargs:  #686 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((lo, hi, other))', _coconut_match_args, _coconut_match_kwargs)  #686 (line in Coconut source)
                    lo = _coconut_match_set_name_lo  #686 (line in Coconut source)
                    hi = _coconut_match_set_name_hi  #686 (line in Coconut source)
                    other = _coconut_match_set_name_other  #686 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #686 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, hi, other))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #686 (line in Coconut source)
                    return _coconut_tail_call_of(_ratio)(est, lo, hi, other)  #688 (line in Coconut source)

            ratio, is_ratio_right = maybe(  #686 (line in Coconut source)
                (None, True),  #687 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(_ratio(est, lo, hi, other)) for [lo, hi, other] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #688 (line in Coconut source)
                compared)  #689 (line in Coconut source)
            shown = "".join([  #691 (line in Coconut source)
                prettyEstimate(est),  #692 (line in Coconut source)
                "" if ratio is None else f", {ratio:.2f}x",  #693 (line in Coconut source)
                "" if slowdown is None else _show_slowdown(slowdown)])  #694 (line in Coconut source)
            is_fine = is_ratio_right and (slowdown is None or low <= slowdown <= high)  #696 (line in Coconut source)
            return _coconut_tail_call_of((result if is_fine else testFailed(""))._replace)(  #697 (line in Coconut source)
                resultDescription=shown, resultTime=result.resultTime)  #698 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #679 (line in Coconut source)
        if TYPE_CHECKING:  #679 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #679 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #679 (line in Coconut source)
                _coconut.match_already_handled()  #679 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #679 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #679 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_1))[0]  #679 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, WithLoHi):  #679 (line in Coconut source)
                    _coconut.match_already_handled()  #679 (line in Coconut source)
                else:  #679 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #679 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #679 (line in Coconut source)
            else:  #679 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #679 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #679 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #672 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def _ratio(est: Estimate, low: float, high: float, other: Result) -> (_coconut.typing.Tuple[_coconut.typing.Optional[float], bool]):  #702 (line in Coconut source)
    """How many times as long as another benchmark it takes, and whether that's acceptable."""  #703 (line in Coconut source)
    return _coconut_tail_call_of(maybe)((None, True), lambda found:  #704 (line in Coconut source)
        ((lambda ratio: (ratio, low <= ratio <= high))(  #706 (line in Coconut source)
        (est.estMean / max(1, found.estimate.estMean))))  #705 (line in Coconut source)
        , _estimated(other))  #707 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #702 (line in Coconut source)


def _slowdown(est: Estimate, old: int, deviation: int) -> float:  #710 (line in Coconut source)
    """How many times as long as it used to take, or 1 if that could be chance."""  #711 (line in Coconut source)
    return (  #712 (line in Coconut source)
        1.0  #713 (line in Coconut source)
        if abs(est.estMean - old) < max(2 * est.estStdev, deviation)  #714 (line in Coconut source)
        else est.estMean / max(1, old))  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slowdown)  #710 (line in Coconut source)


def _show_slowdown(ratio: float) -> str:  #719 (line in Coconut source)
    _coconut_where_percents_0 = int((ratio - 1) * 100)  #724 (line in Coconut source)
    _coconut_where_word_0 = "more" if _coconut_where_percents_0 > 0 else "less"  #725 (line in Coconut source)


    # Reporters:

    #: the mean time that each benchmark had, and two standard deviations
    return (",       same as baseline"  #720 (line in Coconut source)
        if not  #721 (line in Coconut source)
        _coconut_where_percents_0 else f", {abs(_coconut_where_percents_0):2} % {_coconut_where_word_0} than baseline".replace(" %", "%"))  #722 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_slowdown)  #719 (line in Coconut source)


if TYPE_CHECKING:  #731 (line in Coconut source)
    _Baseline = _coconut.TypeAliasType("_Baseline", 'T.Mapping[str, (_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #731 (line in Coconut source)
else:  #731 (line in Coconut source)
    _Baseline = _coconut_type_alias('_Baseline', 'T.Mapping[str, (_coconut.typing.Tuple[int, int])]', _coconut.globals())  #731 (line in Coconut source)

if TYPE_CHECKING:  #732 (line in Coconut source)
    _Row = _coconut.TypeAliasType("_Row", '(_coconut.typing.Tuple[str, int, int])')  # type: _coconut.typing.TypeAlias  #732 (line in Coconut source)
else:  #732 (line in Coconut source)
    _Row = _coconut_type_alias('_Row', '(_coconut.typing.Tuple[str, int, int])', _coconut.globals())  #732 (line in Coconut source)



@_coconut_tco  #735 (line in Coconut source)
def _read_baseline(contents: str) -> _Baseline:  #735 (line in Coconut source)
    """The results that --csv saved, but for any whose names aren't unique."""  #736 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #737 (line in Coconut source)
        lambda problem: error(f"The baseline isn't one that --csv saved: {problem}"),  #738 (line in Coconut source)
        lambda rows:  #739 (line in Coconut source)
            _coconut_frozendict({name: found[0]  #740 (line in Coconut source)
            for name, found in collectby(_coconut.operator.itemgetter((0)), rows, value_func=_coconut.operator.itemgetter((_coconut.slice(1, None)))).items()  #741 (line in Coconut source)
            if len(found) == 1}),  #742 (line in Coconut source)
        _decode_csv(_Row, HasHeader(), contents))  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_baseline)  #735 (line in Coconut source)


@_coconut_tco  #748 (line in Coconut source)
def _path_reporter(  #748 (line in Coconut source)
    tp: T.Any,  #749 (line in Coconut source)
    write: _coconut.typing.Callable[[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]], IO[T.Any]]  #750 (line in Coconut source)
    ) -> Ingredient:  #751 (line in Coconut source)
    """Writes the benchmarks' results to the file that an option gives, if it does."""  #752 (line in Coconut source)
    return _coconut_tail_call_of(TestReporter)([Option(tp),], lambda options, tree: (fmap)(  #753 (line in Coconut source)
        lambda path: _coconut_partial(_write_results, _coconut_partial(write, path), testsNames(options, tree)),  #754 (line in Coconut source)
        lookupOption(tp, options).path))  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_reporter)  #748 (line in Coconut source)


@do  #758 (line in Coconut source)
@_coconut_lazy_annotated  #759 (line in Coconut source)
async def _write_results(  #759 (line in Coconut source)
    write: _coconut.typing.Callable[[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]], IO[T.Any]],  #760 (line in Coconut source)
    names: _coconut.typing.Sequence[TestName],  #761 (line in Coconut source)
    statuses: StatusMap  #762 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #763 (line in Coconut source)
    results = await mapM(_coconut_base_compose(_wait_for, (atomically, 0, False)), statuses.values())  #764 (line in Coconut source)
    await write([  #765 (line in Coconut source)
        (name, found.estimate)  #766 (line in Coconut source)
        for name, result in zip(names, results)  #767 (line in Coconut source)
        for found in _estimated(result)])  #768 (line in Coconut source)
    return pure(lambda _: IO.__pure__(all((resultSuccessful(result) for result in results))))  #770 (line in Coconut source)



@_coconut_tco  #773 (line in Coconut source)
def _write_csv(path: str, results: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]) -> IO[Unit]:  #773 (line in Coconut source)
    repeated = [  #774 (line in Coconut source)
        name  #775 (line in Coconut source)
        for name, times in collections.Counter((name for name, _ in results)).items()  #776 (line in Coconut source)
        if times > 1]  #777 (line in Coconut source)
    if repeated:  #779 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(hPutStrLn(stderr, (  #780 (line in Coconut source)
            f"CSV report cannot proceed, because name '{repeated[0]}' corresponds to two or more benchmarks."  #781 (line in Coconut source)
            + " Please disambiguate them.")),  #782 (line in Coconut source)
            exitFailure)  #783 (line in Coconut source)
    rows = _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [("Name", "Mean (ps)", "2*Stdev (ps)"),], lambda: (  #784 (line in Coconut source)
        (name, est.estMean, 2 * est.estStdev) for name, est in results))))  #785 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, _encode_csv(rows).decode().replace("\r\n", "\n"))  #787 (line in Coconut source)


#: csvReporter :: Ingredient
#: -- for --csv, which saves the results for a spreadsheet, or for --baseline
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_csv)  #773 (line in Coconut source)


csvReporter: Ingredient = _path_reporter(CsvPath, _write_csv)  #792 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #792 (line in Coconut source)

#: svgReporter :: Ingredient
#: -- for --svg, which draws a bar for each result
svgReporter: Ingredient = _path_reporter(  #796 (line in Coconut source)
    SvgPath, lambda path, results: writeFile(path, _svg(results)))  #797 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #796 (line in Coconut source)


def _svg(results: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]) -> str:  #801 (line in Coconut source)
    _coconut_where_longest_0 = max([1, *(est.estMean + 2 * est.estStdev for _, est in results)])  #811 (line in Coconut source)


    return "".join([  #802 (line in Coconut source)
        f'<svg xmlns="http://www.w3.org/2000/svg" height="{55 * len(results) + 7}" width="960" font-size="16"'  #803 (line in Coconut source)
        + ' font-family="sans-serif" stroke-width="2">\n<g transform="translate(10 0)">\n', *(  #804 (line in Coconut source)
            _svg_bar(i, 360 * i // len(results), 940 / _coconut_where_longest_0, name, est)  #806 (line in Coconut source)
            for i, (name, est) in enumerate(results)),  #807 (line in Coconut source)
        "</g>\n</svg>\n"])  #809 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_svg)  #801 (line in Coconut source)


def _svg_bar(i: int, hue: int, scale: float, name: str, est: Estimate) -> str:  #814 (line in Coconut source)
    _coconut_where_y_0 = 22 + 55 * i  #822 (line in Coconut source)
    _coconut_where_end_0, _coconut_where_spread_0 = scale * est.estMean, scale * 2 * est.estStdev  #823 (line in Coconut source)
    _coconut_where_dark_0 = f"hsl({hue}, 100%, 40%)"  #824 (line in Coconut source)


    #: consoleBenchReporter :: Ingredient
    #: -- tasty's reporter, for benchmarks
    return f'''<g>
<title>{prettyEstimate(est)}</title>
<text fill="{_coconut_where_dark_0}" y="{_coconut_where_y_0}">{_escape(name.removeprefix("All."))} {_show_time(est.estMean)}</text>
<rect y="{_coconut_where_y_0 + 6}" rx="5" height="22" width="{_coconut_where_end_0:.2f}" fill="hsl({hue}, 100%, 80%)" stroke="hsl({hue}, 100%, 55%)" />
<path stroke="{_coconut_where_dark_0}" d="M{_coconut_where_end_0 - _coconut_where_spread_0:.2f} {_coconut_where_y_0 + 11}v12m0 -6H{_coconut_where_end_0 + _coconut_where_spread_0:.2f}m0 -6v12" />
</g>
'''  #821 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_svg_bar)  #814 (line in Coconut source)


consoleBenchReporter: Ingredient = TestReporter(  #829 (line in Coconut source)
    [*ingredientOptions(consoleTestReporter), Option(BaselinePath)],  #830 (line in Coconut source)
    lambda options, tree: (fmap)(  #831 (line in Coconut source)
        lambda report: _coconut_partial(_report_benchmarks, options, tree, report),  #832 (line in Coconut source)
    _console(options, tree)))  #831 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #829 (line in Coconut source)


if TYPE_CHECKING:  #837 (line in Coconut source)
    @_coconut_tco  #837 (line in Coconut source)
    def _console_report(reporter: Ingredient) -> _coconut.typing.Callable[[OptionSet, TestTree], Maybe[Reporter]]:  #837 (line in Coconut source)
        """What tasty's reporter does."""  #837 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, TestReporter, 'TestReporter', 2)  # type: _coconut_matched_fields  #840 (line in Coconut source)
        if _coconut.isinstance(reporter, TestReporter):  #840 (line in Coconut source)
            report = _coconut.data_fields_tuple(_coconut.fields_of(TestReporter)(reporter))[1]  #840 (line in Coconut source)
            return report  #840 (line in Coconut source)
        return error("consoleTestReporter must be a TestReporter")  #841 (line in Coconut source)


else:  #837 (line in Coconut source)
    @_coconut_tco  #837 (line in Coconut source)
    @_coconut_match_params('1 reporter', {"reporter": 'Ingredient', "return": '_coconut.typing.Callable[[OptionSet, TestTree], Maybe[Reporter]]'})  #837 (line in Coconut source)
    def _console_report(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #837 (line in Coconut source)
        """What tasty's reporter does."""  #837 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #837 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #837 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #837 (line in Coconut source)
        if not _coconut_match_check_5:  #840 (line in Coconut source)
            if _coconut_match_args_len == 1:  #840 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #840 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, TestReporter):  #840 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, TestReporter, 'TestReporter', 2)  # type: _coconut_matched_fields  #840 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #840 (line in Coconut source)
                        _coconut_match_set_name_report = _coconut_match_temp_46[1]  #840 (line in Coconut source)
                        if not _coconut_match_kwargs:  #840 (line in Coconut source)
                            _coconut_match_check_5 = True  #840 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #840 (line in Coconut source)
                        _coconut_match_check_5 = None  #840 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_45, TestReporter, 'TestReporter', 2, ())  #840 (line in Coconut source)
            if _coconut_match_check_5:  #840 (line in Coconut source)
                report = _coconut_match_set_name_report  #840 (line in Coconut source)

                return report  #840 (line in Coconut source)

        if not _coconut_match_check_5:  #841 (line in Coconut source)
            if _coconut_match_args_len == 1:  #841 (line in Coconut source)
                if not _coconut_match_kwargs:  #841 (line in Coconut source)
                    _coconut_match_check_5 = True  #841 (line in Coconut source)
            if _coconut_match_check_5:  #841 (line in Coconut source)

                return _coconut_tail_call_of(error)("consoleTestReporter must be a TestReporter")  #841 (line in Coconut source)



        if not _coconut_match_check_5:  #837 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _console_report', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #837 (line in Coconut source)




_console = _console_report(consoleTestReporter)  #844 (line in Coconut source)


@do  #847 (line in Coconut source)
@_coconut_lazy_annotated  #848 (line in Coconut source)
async def _report_benchmarks(  #848 (line in Coconut source)
    options: OptionSet,  #849 (line in Coconut source)
    tree: Benchmark,  #850 (line in Coconut source)
    report: Reporter,  #851 (line in Coconut source)
    statuses: StatusMap  #852 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #853 (line in Coconut source)
    leaves = _leaves(options, tree)  #854 (line in Coconut source)
    baseline: _Baseline = await maybe(  #855 (line in Coconut source)
        IO.__pure__(_coconut_frozendict()),  #856 (line in Coconut source)
        _coconut_base_compose(readFile, (_coconut_partial(fmap, _read_baseline), 0, False)),  #857 (line in Coconut source)
        lookupOption(BaselinePath, options).path)  #858 (line in Coconut source)
    shown: _coconut.typing.Sequence[TVar[T.Any]] = await mapM(lambda _: newTVarIO(NotStarted()), leaves)  #860 (line in Coconut source)
    # the statuses that tasty will report, which follow the real ones until the tests are done
    await forkIO(_follow(list(zip(statuses.values(), shown)), [  #862 (line in Coconut source)
        _coconut_complex_partial(_described, {0: baseline, 1: ".".join(leaf.path)}, 4, ()) for leaf in leaves]  #863 (line in Coconut source)
        , [_compared_status(leaves, list(statuses.values()), leaf.baseline) for leaf in leaves]))  #864 (line in Coconut source)
    return report(dict(zip(statuses, shown)))  #865 (line in Coconut source)



if TYPE_CHECKING:  #868 (line in Coconut source)
    _Compared = _coconut.TypeAliasType("_Compared", 'Maybe[(_coconut.typing.Tuple[float, float, TVar[T.Any]])]')  # type: _coconut.typing.TypeAlias  #868 (line in Coconut source)
else:  #868 (line in Coconut source)
    _Compared = _coconut_type_alias('_Compared', 'Maybe[(_coconut.typing.Tuple[float, float, TVar[T.Any]])]', _coconut.globals())  #868 (line in Coconut source)



@_coconut_tco  #871 (line in Coconut source)
def _compared_status(  #871 (line in Coconut source)
    leaves: _coconut.typing.Sequence[_Leaf],  #872 (line in Coconut source)
    statuses: _coconut.typing.Sequence[TVar[T.Any]],  #873 (line in Coconut source)
    baseline: Maybe[(_coconut.typing.Tuple[float, float, Expr])]  #874 (line in Coconut source)
    ) -> _Compared:  #875 (line in Coconut source)
    """The status of the benchmark that one is compared with, if there's exactly one."""  #876 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #877 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #877 (line in Coconut source)
        if TYPE_CHECKING:  #877 (line in Coconut source)
            _coconut_match_set_name_low = _coconut_sentinel  #877 (line in Coconut source)
            _coconut_match_set_name_high = _coconut_sentinel  #877 (line in Coconut source)
            _coconut_match_set_name_pattern = _coconut_sentinel  #877 (line in Coconut source)
            low = _coconut_sentinel  #877 (line in Coconut source)
            high = _coconut_sentinel  #877 (line in Coconut source)
            pattern = _coconut_sentinel  #877 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #877 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #877 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #877 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((low, high, pattern))', _coconut_match_args, _coconut_match_kwargs)  #877 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_match_args[0]  #877 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 3)):  #877 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((low, high, pattern))', _coconut_match_args, _coconut_match_kwargs)  #877 (line in Coconut source)
        _coconut_match_set_name_low = _coconut_match_temp_47[0]  #877 (line in Coconut source)
        _coconut_match_set_name_high = _coconut_match_temp_47[1]  #877 (line in Coconut source)
        _coconut_match_set_name_pattern = _coconut_match_temp_47[2]  #877 (line in Coconut source)
        if _coconut_match_kwargs:  #877 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((low, high, pattern))', _coconut_match_args, _coconut_match_kwargs)  #877 (line in Coconut source)
        low = _coconut_match_set_name_low  #877 (line in Coconut source)
        high = _coconut_match_set_name_high  #877 (line in Coconut source)
        pattern = _coconut_match_set_name_pattern  #877 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #877 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((low, high, pattern))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #877 (line in Coconut source)
        return ((lambda found: Just((low, high, found[0])) if len(found) == 1 else nothing)([status  #883 (line in Coconut source)
                for leaf, status in zip(leaves, statuses)  #880 (line in Coconut source)
                if exprMatches(pattern, leaf.path)]))  #881 (line in Coconut source)

    return _coconut_tail_call_of((bind))(baseline, (_coconut_lambda_1))  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compared_status)  #871 (line in Coconut source)


@do  #887 (line in Coconut source)
@_coconut_lazy_annotated  #888 (line in Coconut source)
async def _follow(  #888 (line in Coconut source)
    pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[TVar[T.Any], TVar[T.Any]])],  #889 (line in Coconut source)
    describe: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any, Result], Result])],  #890 (line in Coconut source)
    compared: _coconut.typing.Sequence[_Compared]  #891 (line in Coconut source)
    ) -> IO[Unit]:  #892 (line in Coconut source)
    is_done = await atomically(  #893 (line in Coconut source)
        (bind)(mapM(_update, list(zip(pairs, describe, compared))), _all_done))  #894 (line in Coconut source)
    return pure(()) if is_done else _follow(pairs, describe, compared)  #896 (line in Coconut source)



@_coconut_tco  #899 (line in Coconut source)
def _all_done(updates: _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, bool])]) -> STM[bool]:  #899 (line in Coconut source)
    """Whether every test is, or waits if none of them have changed."""  #900 (line in Coconut source)
    if all((done for _, done in updates)):  #901 (line in Coconut source)
        return _coconut_tail_call_of(STM.__pure__)(True)  #901 (line in Coconut source)
    if any((changed for changed, _ in updates)):  #902 (line in Coconut source)
        return _coconut_tail_call_of(STM.__pure__)(False)  #902 (line in Coconut source)
    return retry  #902 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_done)  #899 (line in Coconut source)


@do  #906 (line in Coconut source)
@_coconut_lazy_annotated  #907 (line in Coconut source)
async def _update(  #907 (line in Coconut source)
    item: (_coconut.typing.Tuple[(_coconut.typing.Tuple[TVar[T.Any], TVar[T.Any]]), _coconut.typing.Callable[[T.Any, Result], Result], _Compared])  #908 (line in Coconut source)
    ) -> STM[(_coconut.typing.Tuple[bool, bool])]:  #909 (line in Coconut source)
    """Brings a test's shown status up to date, for whether that changed anything, and whether the test is done."""  #910 (line in Coconut source)
    (status, shown), describe, compared = item  #911 (line in Coconut source)
    new, old = await readTVar(status), await readTVar(shown)  #912 (line in Coconut source)
    if (isinstance)(old, Done):  #913 (line in Coconut source)
        return pure((False, True))  #914 (line in Coconut source)
    elif (isinstance)(new, Done):  #915 (line in Coconut source)
        # (it wasn't run until the one it's compared with was done)
        if TYPE_CHECKING:  #917 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(((fmap)(lambda result: Just((low, high, result)), _wait_for(tv)))) for  #918 (line in Coconut source)
                [low, high, tv] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #917 (line in Coconut source)
        else:  #917 (line in Coconut source)
            @_coconut_tco  #917 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #917 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #917 (line in Coconut source)
                if TYPE_CHECKING:  #917 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_sentinel  #917 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_sentinel  #917 (line in Coconut source)
                    _coconut_match_set_name_tv = _coconut_sentinel  #917 (line in Coconut source)
                    low = _coconut_sentinel  #917 (line in Coconut source)
                    high = _coconut_sentinel  #917 (line in Coconut source)
                    tv = _coconut_sentinel  #917 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #917 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #917 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #917 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((low, high, tv))', _coconut_match_args, _coconut_match_kwargs)  #917 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #917 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 3)):  #917 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((low, high, tv))', _coconut_match_args, _coconut_match_kwargs)  #917 (line in Coconut source)
                _coconut_match_set_name_low = _coconut_match_temp_48[0]  #917 (line in Coconut source)
                _coconut_match_set_name_high = _coconut_match_temp_48[1]  #917 (line in Coconut source)
                _coconut_match_set_name_tv = _coconut_match_temp_48[2]  #917 (line in Coconut source)
                if _coconut_match_kwargs:  #917 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((low, high, tv))', _coconut_match_args, _coconut_match_kwargs)  #917 (line in Coconut source)
                low = _coconut_match_set_name_low  #917 (line in Coconut source)
                high = _coconut_match_set_name_high  #917 (line in Coconut source)
                tv = _coconut_match_set_name_tv  #917 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #917 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((low, high, tv))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #917 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda result: Just((low, high, result)), _wait_for(tv))  #918 (line in Coconut source)

        other = await maybe(STM.__pure__(nothing), (  #917 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(((fmap)(lambda result: Just((low, high, result)), _wait_for(tv)))) for  #918 (line in Coconut source)
            [low, high, tv] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #917 (line in Coconut source)
            , compared)  #919 (line in Coconut source)
        await writeTVar(shown, Done(describe(other, new.result)))  #920 (line in Coconut source)
        return pure((True, True))  #921 (line in Coconut source)
    elif new == old:  #922 (line in Coconut source)
        return pure((False, False))  #923 (line in Coconut source)
    else:  #924 (line in Coconut source)
        await writeTVar(shown, new)  #925 (line in Coconut source)
        return pure((True, False))  #926 (line in Coconut source)


#: benchIngredients :: [Ingredient]
#: -- listing the benchmarks, or running them

benchIngredients: _coconut.typing.Sequence[Ingredient] = [  #931 (line in Coconut source)
    listingTests,  #932 (line in Coconut source)
    composeReporters(consoleBenchReporter, composeReporters(csvReporter, svgReporter))]  #933 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #931 (line in Coconut source)


@do  #937 (line in Coconut source)
@_coconut_lazy_annotated  #938 (line in Coconut source)
async def defaultMain(benchmarks: _coconut.typing.Iterable[Benchmark]) -> IO[Unit]:  #938 (line in Coconut source)
    """
    defaultMain :: [Benchmark] -> IO ()
    -- runs benchmarks, one at a time, and exits
    """  #942 (line in Coconut source)
    tree = testGroup("All", benchmarks)  #943 (line in Coconut source)
    options = await parseOptions(benchIngredients, tree)  #944 (line in Coconut source)
    # (tasty would show how long it took to do each benchmark)
    alone = setOption(NumThreads(1), setOption(MinDurationToReport(10**12), options))  #946 (line in Coconut source)
    went_well = await maybe(  #947 (line in Coconut source)
        IO.__pure__(False), ident, tryIngredients(benchIngredients, alone, tree))  #948 (line in Coconut source)
    return exitSuccess if went_well else exitFailure  #950 (line in Coconut source)



__all__ = [  #953 (line in Coconut source)
    "RelStDev",  #954 (line in Coconut source)
    "FailIfSlower",  #955 (line in Coconut source)
    "FailIfFaster",  #956 (line in Coconut source)
    "TimeMode",  #957 (line in Coconut source)
    "CsvPath",  #958 (line in Coconut source)
    "SvgPath",  #959 (line in Coconut source)
    "BaselinePath",  #960 (line in Coconut source)
    "Estimate",  #961 (line in Coconut source)
    "WithLoHi",  #962 (line in Coconut source)
    "Benchmarkable",  #963 (line in Coconut source)
    "measureCpuTimeAndStDev",  #964 (line in Coconut source)
    "measureCpuTime",  #965 (line in Coconut source)
    "Env",  #966 (line in Coconut source)
    "nf",  #967 (line in Coconut source)
    "whnf",  #968 (line in Coconut source)
    "nfIO",  #969 (line in Coconut source)
    "whnfIO",  #970 (line in Coconut source)
    "nfAppIO",  #971 (line in Coconut source)
    "whnfAppIO",  #972 (line in Coconut source)
    "bench",  #973 (line in Coconut source)
    "bgroup",  #974 (line in Coconut source)
    "env",  #975 (line in Coconut source)
    "envWithCleanup",  #976 (line in Coconut source)
    "bcompare",  #977 (line in Coconut source)
    "bcompareWithin",  #978 (line in Coconut source)
    "locateBenchmark",  #979 (line in Coconut source)
    "mapLeafBenchmarks",  #980 (line in Coconut source)
    "prettyEstimate",  #981 (line in Coconut source)
    "csvReporter",  #982 (line in Coconut source)
    "svgReporter",  #983 (line in Coconut source)
    "consoleBenchReporter",  #984 (line in Coconut source)
    "benchIngredients",  #985 (line in Coconut source)
    "Benchmark",  #986 (line in Coconut source)
    "CpuTime",  #987 (line in Coconut source)
    "WallTime"]  #988 (line in Coconut source)
