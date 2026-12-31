#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c65e802

# Compiled with Coconut version 3.4.0-post_dev117
# This file was compiled from ../../../../prelude-source/Test/Hspec/Core/Runner.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Hspec.Core.Runner: running a Spec.

    if __name__ == "__main__":
        unIO(hspec(spec))

hspec reads the command line's options (see --help), the options in ~/.hspec
and .hspec, and those in environment variables: HSPEC_OPTIONS, or one for each
option, as in HSPEC_FAIL_FAST=yes. It exits with status 1 if an example fails.
runSpec runs a spec with a Config and nothing else.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
import json as _json  #14 (line in Coconut source)
import os as _os  #15 (line in Coconut source)
import random as _random  #16 (line in Coconut source)
import shlex as _shlex  #17 (line in Coconut source)
import sys as _sys  #18 (line in Coconut source)
import time as _time  #19 (line in Coconut source)

from prelude.base.classes import alt  #21 (line in Coconut source)
from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.classes import seqM  #21 (line in Coconut source)
from prelude.base.do_notation import do  #22 (line in Coconut source)
from prelude.base.foldable import mapM_  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Either  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancelMany  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #26 (line in Coconut source)
from prelude.Control.Concurrent.QSem import QSem  #27 (line in Coconut source)
from prelude.Control.Concurrent.QSem import newQSem  #27 (line in Coconut source)
from prelude.Control.Concurrent.QSem import waitQSem  #27 (line in Coconut source)
from prelude.Control.Concurrent.QSem import signalQSem  #27 (line in Coconut source)
from prelude.Control.Exception import bracket_  #28 (line in Coconut source)
from prelude.Control.Exception import finally_  #28 (line in Coconut source)
from prelude.Control.Monad import foldM  #29 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  #30 (line in Coconut source)
from prelude.Data.IORef import newIORef  #31 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #31 (line in Coconut source)
from prelude.Data.IORef import readIORef  #31 (line in Coconut source)
from prelude.System.Console.GetOpt import Option  #32 (line in Coconut source)
from prelude.System.Console.GetOpt import NoArg  #32 (line in Coconut source)
from prelude.System.Console.GetOpt import ReqArg  #32 (line in Coconut source)
from prelude.System.Console.GetOpt import Permute  #32 (line in Coconut source)
from prelude.System.Console.GetOpt import getOpt  #32 (line in Coconut source)
from prelude.System.Console.GetOpt import usageInfo  #32 (line in Coconut source)
from prelude.System.Environment import getArgs  #40 (line in Coconut source)
from prelude.System.Environment import getEnvironment  #40 (line in Coconut source)
from prelude.System.Environment import getProgName  #40 (line in Coconut source)
from prelude.System.Environment import withArgs  #40 (line in Coconut source)
from prelude.System.Exit import exitFailure  #41 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #41 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #42 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import Path  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import Formatter  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import FormatConfig  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import checks  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import specdoc  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import progress  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import failed_examples  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import silent  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import formatRequirement  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import joinPath  #43 (line in Coconut source)
import prelude.Test.Hspec.Core.Formatters as _F  #55 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Spec  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Tree  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Forest  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Node  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import NodeWithCleanup  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Leaf  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Item  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Params  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Result  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import ResultStatus  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Reason  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Error  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Success  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Pending  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Failure  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import safeEvaluate  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _filter_forest  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _focus_forest  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _items  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _map_items  #56 (line in Coconut source)


class Summary(_coconut.NamedTuple("Summary", [("summaryExamples", 'int'), ("summaryFailures", 'int')])):  #75 (line in Coconut source)
    """
    data Summary = Summary {summaryExamples :: Int, summaryFailures :: Int}
    -- a Monoid
    """  #79 (line in Coconut source)

    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('summaryExamples', 'summaryFailures')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        summaryExamples: int  #75 (line in Coconut source)
        summaryFailures: int  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (summaryExamples, summaryFailures,) = _coconut.data_field_getters(2)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

    def __mappend__(self, other: Summary) -> Summary:  #81 (line in Coconut source)
        return Summary(  #82 (line in Coconut source)
            self.summaryExamples + other.summaryExamples,  #83 (line in Coconut source)
            self.summaryFailures + other.summaryFailures)  #84 (line in Coconut source)


    @staticmethod  #87 (line in Coconut source)
    def __mempty__() -> Summary:  #88 (line in Coconut source)
        return Summary(0, 0)  #88 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('summaryExamples', 'summaryFailures'))  #88 (line in Coconut source)

def isSuccess(summary: Summary) -> bool:  #91 (line in Coconut source)
    """
    isSuccess :: Summary -> Bool
    """  #94 (line in Coconut source)
    return summary.summaryFailures == 0  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def evaluateSummary(summary: Summary) -> IO[Unit]:  #98 (line in Coconut source)
    """
    evaluateSummary :: Summary -> IO ()
    -- exits with status 1 if anything failed
    """  #102 (line in Coconut source)
    if isSuccess(summary):  #103 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #103 (line in Coconut source)
    return exitFailure  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluateSummary)  #98 (line in Coconut source)


class Config(_coconut.NamedTuple("Config", [("configIgnoreConfigFile", 'bool'), ("configDryRun", 'bool'), ("configFocusedOnly", 'bool'), ("configFailOnEmpty", 'bool'), ("configFailOnFocused", 'bool'), ("configFailOnPending", 'bool'), ("configFailOnEmptyDescription", 'bool'), ("configFailFast", 'bool'), ("configRandomize", 'bool'), ("configSeed", 'Maybe[int]'), ("configFailureReport", 'Maybe[str]'), ("configRerun", 'bool'), ("configRerunAllOnSuccess", 'bool'), ("configFilterPredicate", 'Maybe[_coconut.typing.Callable[[Path], bool]]'), ("configSkipPredicate", 'Maybe[_coconut.typing.Callable[[Path], bool]]'), ("configQuickCheckMaxSuccess", 'Maybe[int]'), ("configQuickCheckMaxDiscardRatio", 'Maybe[int]'), ("configQuickCheckMaxSize", 'Maybe[int]'), ("configQuickCheckMaxShrinks", 'Maybe[int]'), ("configColorMode", 'Maybe[bool]'), ("configUnicodeMode", 'Maybe[bool]'), ("configDiff", 'bool'), ("configDiffContext", 'Maybe[int]'), ("configTimes", 'bool'), ("configPrintCpuTime", 'bool'), ("configExpertMode", 'bool'), ("configFormatter", 'Maybe[Formatter]'), ("configConcurrentJobs", 'Maybe[int]')])):  #106 (line in Coconut source)
    """
    data Config = Config {configDryRun :: Bool, configFailFast :: Bool, configFilterPredicate :: Maybe (Path -> Bool), ...}
    -- change defaultConfig with _replace. configColorMode and
    --  configUnicodeMode are Nothing() to find out what's supported
    """  #140 (line in Coconut source)


    #: defaultConfig :: Config
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('configIgnoreConfigFile', 'configDryRun', 'configFocusedOnly', 'configFailOnEmpty', 'configFailOnFocused', 'configFailOnPending', 'configFailOnEmptyDescription', 'configFailFast', 'configRandomize', 'configSeed', 'configFailureReport', 'configRerun', 'configRerunAllOnSuccess', 'configFilterPredicate', 'configSkipPredicate', 'configQuickCheckMaxSuccess', 'configQuickCheckMaxDiscardRatio', 'configQuickCheckMaxSize', 'configQuickCheckMaxShrinks', 'configColorMode', 'configUnicodeMode', 'configDiff', 'configDiffContext', 'configTimes', 'configPrintCpuTime', 'configExpertMode', 'configFormatter', 'configConcurrentJobs')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        configIgnoreConfigFile: bool  #106 (line in Coconut source)
        configDryRun: bool  #106 (line in Coconut source)
        configFocusedOnly: bool  #106 (line in Coconut source)
        configFailOnEmpty: bool  #106 (line in Coconut source)
        configFailOnFocused: bool  #106 (line in Coconut source)
        configFailOnPending: bool  #106 (line in Coconut source)
        configFailOnEmptyDescription: bool  #106 (line in Coconut source)
        configFailFast: bool  #106 (line in Coconut source)
        configRandomize: bool  #106 (line in Coconut source)
        configSeed: Maybe[int]  #106 (line in Coconut source)
        configFailureReport: Maybe[str]  #106 (line in Coconut source)
        configRerun: bool  #106 (line in Coconut source)
        configRerunAllOnSuccess: bool  #106 (line in Coconut source)
        configFilterPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]  #106 (line in Coconut source)
        configSkipPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]  #106 (line in Coconut source)
        configQuickCheckMaxSuccess: Maybe[int]  #106 (line in Coconut source)
        configQuickCheckMaxDiscardRatio: Maybe[int]  #106 (line in Coconut source)
        configQuickCheckMaxSize: Maybe[int]  #106 (line in Coconut source)
        configQuickCheckMaxShrinks: Maybe[int]  #106 (line in Coconut source)
        configColorMode: Maybe[bool]  #106 (line in Coconut source)
        configUnicodeMode: Maybe[bool]  #106 (line in Coconut source)
        configDiff: bool  #106 (line in Coconut source)
        configDiffContext: Maybe[int]  #106 (line in Coconut source)
        configTimes: bool  #106 (line in Coconut source)
        configPrintCpuTime: bool  #106 (line in Coconut source)
        configExpertMode: bool  #106 (line in Coconut source)
        configFormatter: Maybe[Formatter]  #106 (line in Coconut source)
        configConcurrentJobs: Maybe[int]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (configIgnoreConfigFile, configDryRun, configFocusedOnly, configFailOnEmpty, configFailOnFocused, configFailOnPending, configFailOnEmptyDescription, configFailFast, configRandomize, configSeed, configFailureReport, configRerun, configRerunAllOnSuccess, configFilterPredicate, configSkipPredicate, configQuickCheckMaxSuccess, configQuickCheckMaxDiscardRatio, configQuickCheckMaxSize, configQuickCheckMaxShrinks, configColorMode, configUnicodeMode, configDiff, configDiffContext, configTimes, configPrintCpuTime, configExpertMode, configFormatter, configConcurrentJobs,) = _coconut.data_field_getters(28)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    def __new__(cls,  #106 (line in Coconut source)
        configIgnoreConfigFile: bool=False,  #107 (line in Coconut source)
        configDryRun: bool=False,  #108 (line in Coconut source)
        configFocusedOnly: bool=False,  #109 (line in Coconut source)
        configFailOnEmpty: bool=False,  #110 (line in Coconut source)
        configFailOnFocused: bool=False,  #111 (line in Coconut source)
        configFailOnPending: bool=False,  #112 (line in Coconut source)
        configFailOnEmptyDescription: bool=False,  #113 (line in Coconut source)
        configFailFast: bool=False,  #114 (line in Coconut source)
        configRandomize: bool=False,  #115 (line in Coconut source)
        configSeed: Maybe[int]=nothing,  #116 (line in Coconut source)
        configFailureReport: Maybe[str]=nothing,  #117 (line in Coconut source)
        configRerun: bool=False,  #118 (line in Coconut source)
        configRerunAllOnSuccess: bool=False,  #119 (line in Coconut source)
        configFilterPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]=nothing,  #120 (line in Coconut source)
        configSkipPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]=nothing,  #121 (line in Coconut source)
        configQuickCheckMaxSuccess: Maybe[int]=nothing,  #122 (line in Coconut source)
        configQuickCheckMaxDiscardRatio: Maybe[int]=nothing,  #123 (line in Coconut source)
        configQuickCheckMaxSize: Maybe[int]=nothing,  #124 (line in Coconut source)
        configQuickCheckMaxShrinks: Maybe[int]=nothing,  #125 (line in Coconut source)
        configColorMode: Maybe[bool]=nothing,  #126 (line in Coconut source)
        configUnicodeMode: Maybe[bool]=nothing,  #127 (line in Coconut source)
        configDiff: bool=True,  #128 (line in Coconut source)
        configDiffContext: Maybe[int]=Just(3),  #129 (line in Coconut source)
        configTimes: bool=False,  #130 (line in Coconut source)
        configPrintCpuTime: bool=False,  #131 (line in Coconut source)
        configExpertMode: bool=False,  #132 (line in Coconut source)
        configFormatter: Maybe[Formatter]=nothing,  #133 (line in Coconut source)
        configConcurrentJobs: Maybe[int]=nothing):  #134 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (configIgnoreConfigFile, configDryRun, configFocusedOnly, configFailOnEmpty, configFailOnFocused, configFailOnPending, configFailOnEmptyDescription, configFailFast, configRandomize, configSeed, configFailureReport, configRerun, configRerunAllOnSuccess, configFilterPredicate, configSkipPredicate, configQuickCheckMaxSuccess, configQuickCheckMaxDiscardRatio, configQuickCheckMaxSize, configQuickCheckMaxShrinks, configColorMode, configUnicodeMode, configDiff, configDiffContext, configTimes, configPrintCpuTime, configExpertMode, configFormatter, configConcurrentJobs))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17], 18: __new__.__defaults__[18], 19: __new__.__defaults__[19], 20: __new__.__defaults__[20], 21: __new__.__defaults__[21], 22: __new__.__defaults__[22], 23: __new__.__defaults__[23], 24: __new__.__defaults__[24], 25: __new__.__defaults__[25], 26: __new__.__defaults__[26], 27: __new__.__defaults__[27]}  #106 (line in Coconut source)
        _field_defaults = {"configIgnoreConfigFile": __new__.__defaults__[0], "configDryRun": __new__.__defaults__[1], "configFocusedOnly": __new__.__defaults__[2], "configFailOnEmpty": __new__.__defaults__[3], "configFailOnFocused": __new__.__defaults__[4], "configFailOnPending": __new__.__defaults__[5], "configFailOnEmptyDescription": __new__.__defaults__[6], "configFailFast": __new__.__defaults__[7], "configRandomize": __new__.__defaults__[8], "configSeed": __new__.__defaults__[9], "configFailureReport": __new__.__defaults__[10], "configRerun": __new__.__defaults__[11], "configRerunAllOnSuccess": __new__.__defaults__[12], "configFilterPredicate": __new__.__defaults__[13], "configSkipPredicate": __new__.__defaults__[14], "configQuickCheckMaxSuccess": __new__.__defaults__[15], "configQuickCheckMaxDiscardRatio": __new__.__defaults__[16], "configQuickCheckMaxSize": __new__.__defaults__[17], "configQuickCheckMaxShrinks": __new__.__defaults__[18], "configColorMode": __new__.__defaults__[19], "configUnicodeMode": __new__.__defaults__[20], "configDiff": __new__.__defaults__[21], "configDiffContext": __new__.__defaults__[22], "configTimes": __new__.__defaults__[23], "configPrintCpuTime": __new__.__defaults__[24], "configExpertMode": __new__.__defaults__[25], "configFormatter": __new__.__defaults__[26], "configConcurrentJobs": __new__.__defaults__[27]}  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('configIgnoreConfigFile', 'configDryRun', 'configFocusedOnly', 'configFailOnEmpty', 'configFailOnFocused', 'configFailOnPending', 'configFailOnEmptyDescription', 'configFailFast', 'configRandomize', 'configSeed', 'configFailureReport', 'configRerun', 'configRerunAllOnSuccess', 'configFilterPredicate', 'configSkipPredicate', 'configQuickCheckMaxSuccess', 'configQuickCheckMaxDiscardRatio', 'configQuickCheckMaxSize', 'configQuickCheckMaxShrinks', 'configColorMode', 'configUnicodeMode', 'configDiff', 'configDiffContext', 'configTimes', 'configPrintCpuTime', 'configExpertMode', 'configFormatter', 'configConcurrentJobs'))  #106 (line in Coconut source)

defaultConfig = Config()  #144 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def configAddFilter(pred: _coconut.typing.Callable[[Path], bool], config: Config) -> Config:  #147 (line in Coconut source)
    """
    configAddFilter :: (Path -> Bool) -> Config -> Config
    -- also runs the examples that pred holds for (once there's a filter,
    --  only what one holds for runs)
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(configFilterPredicate=_either_of(config.configFilterPredicate, pred))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(configAddFilter)  #147 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _either_of(old: Maybe[_coconut.typing.Callable[[Path], bool]], new: _coconut.typing.Callable[[Path], bool]) -> Maybe[_coconut.typing.Callable[[Path], bool]]:  #156 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        if _coconut.isinstance(old, Just):  #158 (line in Coconut source)
            _coconut_case_old_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #158 (line in Coconut source)
            return Just(lambda path: _coconut_case_old_0(path) or new(path))  #158 (line in Coconut source)
        return Just(new)  #159 (line in Coconut source)


else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('1 old, new', {"old": 'Maybe[_coconut.typing.Callable[[Path], bool]]', "new": '_coconut.typing.Callable[[Path], bool]', "return": 'Maybe[_coconut.typing.Callable[[Path], bool]]'})  #156 (line in Coconut source)
    def _either_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
        if not _coconut_match_check_0:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #158 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just):  #158 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_1  #158 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_2[0]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #158 (line in Coconut source)
                        _coconut_match_check_0 = None  #158 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                old = _coconut_match_set_name_old  #158 (line in Coconut source)
                new = _coconut_match_set_name_new  #158 (line in Coconut source)

                return _coconut_tail_call_of(Just)(lambda path: old(path) or new(path))  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #159 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_3  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                new = _coconut_match_set_name_new  #159 (line in Coconut source)

                return _coconut_tail_call_of(Just)(new)  #159 (line in Coconut source)



        if not _coconut_match_check_0:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _either_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #156 (line in Coconut source)




def filterPredicate(pattern: str) -> (_coconut.typing.Callable[[Path], bool]):  #162 (line in Coconut source)
    """
    filterPredicate :: String -> Path -> Bool
    """  #165 (line in Coconut source)
    return lambda path: pattern in joinPath(path) or pattern in formatRequirement(path)  #166 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterPredicate)  #162 (line in Coconut source)


class _Option(_coconut.NamedTuple("_Option", [("short", 'str'), ("name", 'str'), ("parse", '_coconut.typing.Callable[[str], T.Any]'), ("change", '_coconut.typing.Callable[[Config, T.Any], Config]'), ("description", 'str'), ("arg", '_coconut.typing.Optional[str]')])):  #172 (line in Coconut source)
    """
    An option: parse gives what change puts into the config, or raises a
    ValueError. A flag has no arg, and parse and change get "yes" or "no".
    """  #183 (line in Coconut source)


    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('short', 'name', 'parse', 'change', 'description', 'arg')  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        short: str  #172 (line in Coconut source)
        name: str  #172 (line in Coconut source)
        parse: _coconut.typing.Callable[[str], T.Any]  #172 (line in Coconut source)
        change: _coconut.typing.Callable[[Config, T.Any], Config]  #172 (line in Coconut source)
        description: str  #172 (line in Coconut source)
        arg: _coconut.typing.Optional[str]  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (short, name, parse, change, description, arg,) = _coconut.data_field_getters(6)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    def __new__(cls,  #172 (line in Coconut source)
        short: str,  #173 (line in Coconut source)
        name: str,  #174 (line in Coconut source)
        parse: _coconut.typing.Callable[[str], T.Any],  #175 (line in Coconut source)
        change: _coconut.typing.Callable[[Config, T.Any], Config],  #176 (line in Coconut source)
        description: str,  #177 (line in Coconut source)
        arg: _coconut.typing.Optional[str]=None):  #178 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (short, name, parse, change, description, arg))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0]}  #172 (line in Coconut source)
        _field_defaults = {"arg": __new__.__defaults__[0]}  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('short', 'name', 'parse', 'change', 'description', 'arg'))  #172 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def _yes_or_no(text: str) -> bool:  #186 (line in Coconut source)
    return _coconut_tail_call_of(_lookup)({"yes": True, "no": False}, text)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yes_or_no)  #186 (line in Coconut source)


def _flag(name: str, field: str, description: str, short: str="") -> _Option:  #189 (line in Coconut source)
    return _Option(  #190 (line in Coconut source)
        short,  #191 (line in Coconut source)
        name,  #192 (line in Coconut source)
        _yes_or_no,  #193 (line in Coconut source)
        lambda config, on: config._replace(**{field: on}),  #194 (line in Coconut source)
        description)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag)  #189 (line in Coconut source)


def _number(name: str, field: str, description: str, short: str="") -> _Option:  #199 (line in Coconut source)
    return _Option(  #200 (line in Coconut source)
        short,  #201 (line in Coconut source)
        name,  #202 (line in Coconut source)
        int,  #203 (line in Coconut source)
        lambda config, n: config._replace(**{field: Just(n)}),  #204 (line in Coconut source)
        description,  #205 (line in Coconut source)
        "N")  #206 (line in Coconut source)


#: the formatters that --format knows
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #199 (line in Coconut source)


_formatters = {  #211 (line in Coconut source)
    "checks": checks,  #212 (line in Coconut source)
    "specdoc": specdoc,  #213 (line in Coconut source)
    "progress": progress,  #214 (line in Coconut source)
    "failed-examples": failed_examples,  #215 (line in Coconut source)
    "silent": silent}  #216 (line in Coconut source)

_fail_on = {  #219 (line in Coconut source)
    "empty": "configFailOnEmpty",  #220 (line in Coconut source)
    "focused": "configFailOnFocused",  #221 (line in Coconut source)
    "pending": "configFailOnPending",  #222 (line in Coconut source)
    "empty-description": "configFailOnEmptyDescription"}  #223 (line in Coconut source)


def _parse_fail_on(text: str) -> T.List[str]:  #227 (line in Coconut source)
    return [_lookup(_fail_on, item) for item in text.split(",")]  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_fail_on)  #227 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #232 (line in Coconut source)

def _lookup(options: T.Mapping[str, _coconut_typevar_A_0], name: str) -> _coconut_typevar_A_0:  #232 (line in Coconut source)
    if name not in options:  #233 (line in Coconut source)
        raise ValueError(name)  #234 (line in Coconut source)
    return options[name]  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #232 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def _set_all(fields: _coconut.typing.Iterable[str], on: bool, config: Config) -> Config:  #238 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(  #238 (line in Coconut source)
        **{field: on for field in fields})  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_all)  #238 (line in Coconut source)


_options = [  #243 (line in Coconut source)
    _Option(  #244 (line in Coconut source)
        "m", "match", filterPredicate, lambda config, pred: configAddFilter(pred, config),  #245 (line in Coconut source)
        "only run examples that match given PATTERN", "PATTERN"),  #246 (line in Coconut source)
    _Option(  #248 (line in Coconut source)
        "", "skip", filterPredicate, lambda config, pred: (  #249 (line in Coconut source)
            config._replace(  #250 (line in Coconut source)
                configSkipPredicate=_either_of(config.configSkipPredicate, pred)))  #251 (line in Coconut source)
        , "skip examples that match given PATTERN", "PATTERN"),  #253 (line in Coconut source)
    _flag(  #255 (line in Coconut source)
        "dry-run",  #256 (line in Coconut source)
        "configDryRun",  #257 (line in Coconut source)
        "pretend that everything passed; don't verify anything"),  #258 (line in Coconut source)
    _flag(  #260 (line in Coconut source)
        "focused-only",  #261 (line in Coconut source)
        "configFocusedOnly",  #262 (line in Coconut source)
        "do not run anything, unless there are focused spec items"),  #263 (line in Coconut source)
    _Option(  #265 (line in Coconut source)
        "",  #266 (line in Coconut source)
        "fail-on",  #267 (line in Coconut source)
        _parse_fail_on,  #268 (line in Coconut source)
        lambda config, fields: _set_all(fields, True, config),  #269 (line in Coconut source)
        "fail on given ITEMS, separated by commas: " + ", ".join(_fail_on), "ITEMS"),  #270 (line in Coconut source)
    _Option(  #272 (line in Coconut source)
        "",  #273 (line in Coconut source)
        "no-fail-on",  #274 (line in Coconut source)
        _parse_fail_on,  #275 (line in Coconut source)
        lambda config, fields: _set_all(fields, False, config),  #276 (line in Coconut source)
        "do not fail on given ITEMS", "ITEMS"),  #277 (line in Coconut source)
    _Option(  #279 (line in Coconut source)
        "", "strict", _yes_or_no,  #280 (line in Coconut source)
        lambda config, on: _set_all(  #281 (line in Coconut source)
            ["configFailOnFocused", "configFailOnPending"], on, config),  #282 (line in Coconut source)
        "same as --fail-on=focused,pending"),  #284 (line in Coconut source)
    _flag("fail-fast", "configFailFast", "abort on first failure"),  #286 (line in Coconut source)
    _flag("randomize", "configRandomize", "randomize execution order"),  #287 (line in Coconut source)
    _flag(  #288 (line in Coconut source)
        "rerun",  #289 (line in Coconut source)
        "configRerun",  #290 (line in Coconut source)
        "rerun all examples that failed in the previous test run (needs --failure-report)",  #291 (line in Coconut source)
        "r"),  #292 (line in Coconut source)
    _Option(  #294 (line in Coconut source)
        "",  #295 (line in Coconut source)
        "failure-report",  #296 (line in Coconut source)
        ident,  #297 (line in Coconut source)
        lambda config, path: config._replace(configFailureReport=Just(path)),  #298 (line in Coconut source)
        "read/write a failure report for use with --rerun", "FILE"),  #299 (line in Coconut source)
    _flag(  #301 (line in Coconut source)
        "rerun-all-on-success", "configRerunAllOnSuccess",  #302 (line in Coconut source)
        "run everything after a previously failing rerun succeeds for the first time"),  #303 (line in Coconut source)
    _number(  #305 (line in Coconut source)
        "jobs",  #306 (line in Coconut source)
        "configConcurrentJobs",  #307 (line in Coconut source)
        "run at most N parallelizable tests simultaneously",  #308 (line in Coconut source)
        "j"),  #309 (line in Coconut source)
    _number("seed", "configSeed", "used seed for --randomize and QuickCheck properties"),  #311 (line in Coconut source)
    _Option(  #312 (line in Coconut source)
        "f",  #313 (line in Coconut source)
        "format",  #314 (line in Coconut source)
        _coconut_partial(_lookup, _formatters),  #315 (line in Coconut source)
        lambda config, fmt: config._replace(configFormatter=Just(fmt)),  #316 (line in Coconut source)
        "use a custom formatter; this can be one of " + ", ".join(_formatters), "NAME"),  #317 (line in Coconut source)
    _Option(  #319 (line in Coconut source)
        "",  #320 (line in Coconut source)
        "color",  #321 (line in Coconut source)
        _yes_or_no,  #322 (line in Coconut source)
        lambda config, on: config._replace(configColorMode=Just(on)),  #323 (line in Coconut source)
        "colorize the output"),  #324 (line in Coconut source)
    _Option(  #326 (line in Coconut source)
        "",  #327 (line in Coconut source)
        "unicode",  #328 (line in Coconut source)
        _yes_or_no,  #329 (line in Coconut source)
        lambda config, on: config._replace(configUnicodeMode=Just(on)),  #330 (line in Coconut source)
        "output unicode"),  #331 (line in Coconut source)
    _flag("diff", "configDiff", "show colorized diffs"),  #333 (line in Coconut source)
    _Option(  #334 (line in Coconut source)
        "", "diff-context", lambda text: nothing if text == "full" else Just(int(text)),  #335 (line in Coconut source)
        lambda config, n: config._replace(configDiffContext=n),  #336 (line in Coconut source)
        "output N lines of diff context, or 'full'",  #337 (line in Coconut source)
        "N"),  #338 (line in Coconut source)
    _flag("times", "configTimes", "report times for individual spec items"),  #340 (line in Coconut source)
    _flag("print-cpu-time", "configPrintCpuTime", "include used CPU time in summary"),  #341 (line in Coconut source)
    _flag("expert", "configExpertMode", "be less verbose"),  #342 (line in Coconut source)
    _number(  #343 (line in Coconut source)
        "qc-max-success",  #344 (line in Coconut source)
        "configQuickCheckMaxSuccess",  #345 (line in Coconut source)
        "successful tests before a property succeeds",  #346 (line in Coconut source)
        "a"),  #347 (line in Coconut source)
    _number(  #349 (line in Coconut source)
        "qc-max-discard",  #350 (line in Coconut source)
        "configQuickCheckMaxDiscardRatio",  #351 (line in Coconut source)
        "discarded tests per successful one before giving up"),  #352 (line in Coconut source)
    _number(  #354 (line in Coconut source)
        "qc-max-size",  #355 (line in Coconut source)
        "configQuickCheckMaxSize",  #356 (line in Coconut source)
        "size to use for the biggest test cases"),  #357 (line in Coconut source)
    _number(  #359 (line in Coconut source)
        "qc-max-shrinks",  #360 (line in Coconut source)
        "configQuickCheckMaxShrinks",  #361 (line in Coconut source)
        "shrinks to perform before giving up"),  #362 (line in Coconut source)
    _flag(  #364 (line in Coconut source)
        "ignore-dot-hspec",  #365 (line in Coconut source)
        "configIgnoreConfigFile",  #366 (line in Coconut source)
        "do not read options from ~/.hspec and .hspec")]  #367 (line in Coconut source)


#: what --help parses as
_help = object()  #373 (line in Coconut source)


def _descriptions(opt: _Option) -> T.List[Option[T.Any]]:  #376 (line in Coconut source)
    """opt for getOpt, whose results are pairs of an _Option and its argument."""  #377 (line in Coconut source)
    return [Option(opt.short, [opt.name,], ReqArg(lambda text: (opt, text), opt.arg), opt.description),] if opt.arg is not None else [  #378 (line in Coconut source)
        Option(opt.short, [opt.name,], NoArg((opt, "yes")), opt.description),  #379 (line in Coconut source)
        Option("", ["no-" + opt.name,], NoArg((opt, "no")), "")]  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_descriptions)  #376 (line in Coconut source)


_help_option = Option("", ["help",], NoArg((_help, "")), "display this help and exit")  #384 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def _usage(name: str) -> str:  #387 (line in Coconut source)
    """What --help shows."""  #388 (line in Coconut source)
    return _coconut_tail_call_of(usageInfo)(f"Usage: {name} [OPTION]...\n\nOPTIONS", [_help_option,] + [  #389 (line in Coconut source)
        Option(  #390 (line in Coconut source)
            opt.short,  #391 (line in Coconut source)
            [opt.name,] if opt.arg is not None else ["[no-]" + opt.name,],  #392 (line in Coconut source)
            NoArg(None) if opt.arg is None else ReqArg(ident, opt.arg),  #393 (line in Coconut source)
            opt.description  #394 (line in Coconut source)
        ) for opt in _options])  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_usage)  #387 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def _set_option(name: str, config: Config, setting: T.Any) -> Either[str, Config]:  #399 (line in Coconut source)
    """config with an option and its argument, or an error; name is how the option was given."""  #400 (line in Coconut source)
    _coconut_where_opt_0, _coconut_where_text_0 = setting  #404 (line in Coconut source)
    _coconut_where_parsed_0 = safe_call(_coconut_where_opt_0.parse, _coconut_where_text_0)  #405 (line in Coconut source)


    if _coconut_where_parsed_0.error is None:  #401 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_coconut_where_opt_0.change(config, _coconut_where_parsed_0.result))  #401 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"invalid argument `{_coconut_where_text_0}' for `{name}'")  #402 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_option)  #399 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _parse_options(args: _coconut.typing.Sequence[str], config: Config) -> Either[str, Config]:  #408 (line in Coconut source)
    """
    Reads the options in some arguments, giving an error message if there's
    something wrong with them.
    """  #412 (line in Coconut source)
    settings, others, errors = getOpt(  #413 (line in Coconut source)
        Permute(),  #414 (line in Coconut source)
        [_help_option,] + [d for opt in _options for d in _descriptions(opt)],  #415 (line in Coconut source)
        args)  #416 (line in Coconut source)
    problems = errors + [f"unexpected argument `{arg}'\n" for arg in others]  #418 (line in Coconut source)
    if problems:  #419 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problems[0].rstrip("\n"))  #419 (line in Coconut source)
    if all((opt is not _help for opt, _ in settings)):  #425 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(  #424 (line in Coconut source)
            foldM(  #420 (line in Coconut source)
                lambda config, setting: _set_option("--" + setting[0].name, config, setting),  #421 (line in Coconut source)
                config,  #422 (line in Coconut source)
                settings),  #423 (line in Coconut source)
            Left(""))  #424 (line in Coconut source)
    return _coconut_tail_call_of(Left)("")  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_options)  #408 (line in Coconut source)


@do  #429 (line in Coconut source)
async def _or_exit(result: Either[str, Config]) -> IO[Config]:  #430 (line in Coconut source)
    """
    The config, or an error message and exit (or the usage, for --help, whose
    message is empty).
    """  #434 (line in Coconut source)
    name = await getProgName  #435 (line in Coconut source)
    _coconut_case_match_to_0 = result  #436 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #437 (line in Coconut source)
    if TYPE_CHECKING:  #437 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #437 (line in Coconut source)
        _coconut_match_set_name_config = _coconut_sentinel  #437 (line in Coconut source)
        config = _coconut_sentinel  #437 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #437 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #437 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #437 (line in Coconut source)
            _coconut_match_set_name_config = _coconut_match_temp_4[0]  #437 (line in Coconut source)
            _coconut_case_match_check_0 = True  #437 (line in Coconut source)
    if _coconut_case_match_check_0:  #437 (line in Coconut source)
        config = _coconut_match_set_name_config  #437 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #437 (line in Coconut source)
        return pure(config)  #438 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #439 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #439 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
            if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] == ""):  #439 (line in Coconut source)
                _coconut_case_match_check_0 = True  #439 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #439 (line in Coconut source)
            return (seqM)(IO(lambda: _sys.stdout.write(_usage(name))), exitSuccess)  #440 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #441 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #441 (line in Coconut source)
            msg = _coconut_sentinel  #441 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #441 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #441 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #441 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_6[0]  #441 (line in Coconut source)
                _coconut_case_match_check_0 = True  #441 (line in Coconut source)
        if _coconut_case_match_check_0:  #441 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #441 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #441 (line in Coconut source)
            return (seqM)(IO(  #442 (line in Coconut source)
                lambda: _sys.stderr.write(  #443 (line in Coconut source)
                    f"{name}: {msg}\nTry `{name} --help' for more information.\n")),  #444 (line in Coconut source)
                exitFailure)  #446 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #436 (line in Coconut source)
        if TYPE_CHECKING:  #436 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #436 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #436 (line in Coconut source)
                _coconut.match_already_handled()  #436 (line in Coconut source)
            else:  #436 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #436 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #436 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_exit)  #429 (line in Coconut source)


def _read_options_file(path: str) -> T.List[str]:  #449 (line in Coconut source)
    """The options in a config file, if there is one."""  #450 (line in Coconut source)
    if not _os.path.isfile(path):  #451 (line in Coconut source)
        return []  #452 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #453 (line in Coconut source)
        return _shlex.split(file.read(), comments=True)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_options_file)  #449 (line in Coconut source)


def _environment_options(env: T.Mapping[str, str]) -> T.List[(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[_Option, str])])]:  #457 (line in Coconut source)
    return [  #458 (line in Coconut source)
        (name, (opt, env[name]))  #459 (line in Coconut source)
        for opt in _options  #460 (line in Coconut source)
        for name in ["HSPEC_" + opt.name.upper().replace("-", "_"),]  #461 (line in Coconut source)
        if name in env]  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_environment_options)  #457 (line in Coconut source)


@do  #466 (line in Coconut source)
async def readConfig(config: Config, args: _coconut.typing.Sequence[str]) -> IO[Config]:  #467 (line in Coconut source)
    """
    readConfig :: Config -> [String] -> IO Config
    -- adds the options from the config files, the environment, and args
    """  #471 (line in Coconut source)
    env = dict(await getEnvironment)  #472 (line in Coconut source)
    given = await _or_exit(_parse_options(args, config))  #473 (line in Coconut source)
    files = [] if given.configIgnoreConfigFile or env.get("HSPEC_IGNORE_DOT_HSPEC") == "yes" else await IO(  #474 (line in Coconut source)
        lambda: _read_options_file(_os.path.expanduser("~/.hspec")) + _read_options_file(  #475 (line in Coconut source)
            ".hspec"))  #476 (line in Coconut source)
    from_files = await _or_exit(  #479 (line in Coconut source)
        _parse_options(files + _shlex.split(env.get("HSPEC_OPTIONS", "")), config))  #480 (line in Coconut source)
    if TYPE_CHECKING:  #482 (line in Coconut source)
        _coconut_lambda_0 = (lambda config, _coconut_lambda_arg_1: ([(_set_option(name, config, setting)) for [name, setting] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #483 (line in Coconut source)
    else:  #482 (line in Coconut source)
        @_coconut_tco  #482 (line in Coconut source)
        @_coconut_match_params('2 config, _coconut_match_arg_1')  #482 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #482 (line in Coconut source)
            if TYPE_CHECKING:  #482 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_sentinel  #482 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #482 (line in Coconut source)
                _coconut_match_set_name_setting = _coconut_sentinel  #482 (line in Coconut source)
                config = _coconut_sentinel  #482 (line in Coconut source)
                name = _coconut_sentinel  #482 (line in Coconut source)
                setting = _coconut_sentinel  #482 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #482 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #482 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("config" not in _coconut_match_kwargs)):  #482 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (config, (name, setting))', _coconut_match_args, _coconut_match_kwargs)  #482 (line in Coconut source)
            _coconut_match_set_name_config = _coconut_match_args[0]  #482 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[1]  #482 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #482 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (config, (name, setting))', _coconut_match_args, _coconut_match_kwargs)  #482 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_7[0]  #482 (line in Coconut source)
            _coconut_match_set_name_setting = _coconut_match_temp_7[1]  #482 (line in Coconut source)
            if _coconut_match_kwargs:  #482 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (config, (name, setting))', _coconut_match_args, _coconut_match_kwargs)  #482 (line in Coconut source)
            config = _coconut_match_set_name_config  #482 (line in Coconut source)
            name = _coconut_match_set_name_name  #482 (line in Coconut source)
            setting = _coconut_match_set_name_setting  #482 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #482 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (config, (name, setting))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #482 (line in Coconut source)
            return _coconut_tail_call_of(_set_option)(name, config, setting)  #483 (line in Coconut source)

    from_env = await _or_exit(  #482 (line in Coconut source)
        (asTypeOf)  #486 (line in Coconut source)
        (foldM(  #482 (line in Coconut source)
        (((lambda config, _coconut_lambda_arg_1: ([(_set_option(name, config, setting)) for [name, setting] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #483 (line in Coconut source)
        from_files,  #484 (line in Coconut source)
        _environment_options(env)),  #485 (line in Coconut source)
        Left("")))  #486 (line in Coconut source)
    return _or_exit(_parse_options(args, from_env))  #487 (line in Coconut source)


# Failure reports:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(readConfig)  #466 (line in Coconut source)


class _Report(_coconut.NamedTuple("_Report", [("seed", 'int'), ("paths", 'T.List[Path]')])):  #493 (line in Coconut source)
    __slots__ = ()  #493 (line in Coconut source)
    _coconut_is_data = True  #493 (line in Coconut source)
    __match_args__ = ('seed', 'paths')  #493 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #493 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #493 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #493 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #493 (line in Coconut source)
    def __eq__(self, other):  #493 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #493 (line in Coconut source)
    def __hash__(self):  #493 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #493 (line in Coconut source)
    if not TYPE_CHECKING:  #493 (line in Coconut source)
        seed: int  #493 (line in Coconut source)
        paths: T.List[Path]  #493 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #493 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #493 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #493 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #493 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #493 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, paths,) = _coconut.data_field_getters(2)  #493 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #493 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed', 'paths'))  #493 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def _read_report(path: str) -> Maybe[_Report]:  #496 (line in Coconut source)
    if not _os.path.isfile(path):  #497 (line in Coconut source)
        return nothing  #498 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #499 (line in Coconut source)
        report = _json.load(file)  #500 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #501 (line in Coconut source)
        _Report(  #502 (line in Coconut source)
            report["seed"], [(tuple(groups), name) for groups, name in report["paths"]]))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_report)  #496 (line in Coconut source)


def _write_report(path: str, report: _Report) -> Unit:  #508 (line in Coconut source)
    with open(path, "w", encoding="utf-8") as file:  #509 (line in Coconut source)
        _json.dump({"seed": report.seed, "paths": report.paths}, file)  #510 (line in Coconut source)
    return ()  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_report)  #508 (line in Coconut source)


if TYPE_CHECKING:  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    def _apply_report(report: Maybe[_Report], config: Config) -> Config:  #514 (line in Coconut source)
        """Only runs what failed the last time, with the same seed."""  #514 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
        if _coconut.isinstance(report, Just) and _coconut.bool():  #517 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(report))[0]  #517 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Report)  #517 (line in Coconut source)
            seed = _coconut_case_item_0.seed  #517 (line in Coconut source)
            paths = _coconut_case_item_0.paths  #517 (line in Coconut source)
            return config._replace(  #517 (line in Coconut source)
                configSeed=(alt)(config.configSeed, Just(seed)),  #518 (line in Coconut source)
                configFilterPredicate=(alt)(config.configFilterPredicate, (  #519 (line in Coconut source)
                    Just(lambda path: path in paths) if paths else nothing)))  #520 (line in Coconut source)
        return config  #523 (line in Coconut source)


# Running:


else:  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    @_coconut_match_params('1 report, config', {"report": 'Maybe[_Report]', "config": 'Config', "return": 'Config'})  #514 (line in Coconut source)
    def _apply_report(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #514 (line in Coconut source)
        """Only runs what failed the last time, with the same seed."""  #514 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #514 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #514 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #514 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #514 (line in Coconut source)
        if not _coconut_match_check_1:  #517 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #517 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)):  #517 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #517 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #517 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just):  #517 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_temp_9  #517 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #517 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #517 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, _Report):  #517 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Report and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, _Report, '_Report', 2)  #517 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #517 (line in Coconut source)
                                _coconut_match_set_name_seed = _coconut_match_temp_12[0]  #517 (line in Coconut source)
                                _coconut_match_set_name_paths = _coconut_match_temp_12[1]  #517 (line in Coconut source)
                                if not _coconut_match_kwargs:  #517 (line in Coconut source)
                                    _coconut_match_check_1 = True  #517 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #517 (line in Coconut source)
                        _coconut_match_check_1 = None  #517 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #517 (line in Coconut source)
            if _coconut_match_check_1:  #517 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #517 (line in Coconut source)
                paths = _coconut_match_set_name_paths  #517 (line in Coconut source)
                config = _coconut_match_set_name_config  #517 (line in Coconut source)

                return _coconut_tail_call_of(config._replace)(  #517 (line in Coconut source)
                    configSeed=(alt)(config.configSeed, Just(seed)),  #518 (line in Coconut source)
                    configFilterPredicate=(alt)(config.configFilterPredicate, (  #519 (line in Coconut source)
                        Just(lambda path: path in paths) if paths else nothing)))  #520 (line in Coconut source)

        if not _coconut_match_check_1:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #523 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #523 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_temp_13  #523 (line in Coconut source)
                if not _coconut_match_kwargs:  #523 (line in Coconut source)
                    _coconut_match_check_1 = True  #523 (line in Coconut source)
            if _coconut_match_check_1:  #523 (line in Coconut source)
                config = _coconut_match_set_name_config  #523 (line in Coconut source)

                return config  #523 (line in Coconut source)






        if not _coconut_match_check_1:  #514 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply_report', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #514 (line in Coconut source)




class _coconut_union__Step(_coconut.union_base):  #529 (line in Coconut source)
    """
    What happens while a spec runs, in order. An example's cleanups are those
    of the groups it's in, innermost first, each with whether it's the last
    example in there.
    """  #534 (line in Coconut source)
    __slots__ = ()  #529 (line in Coconut source)
    if TYPE_CHECKING:  #529 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_GroupStarted], _coconut.typing.Type[_GroupDone], _coconut.typing.Type[_Example]], ...]]'  #529 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Step]]'  #529 (line in Coconut source)
    else:  #529 (line in Coconut source)
        _coconut_union_variants = ('_GroupStarted', '_GroupDone', '_Example')  #529 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Step = _coconut.class_named(_coconut_py_str('_Step'))(_coconut_union__Step)  #529 (line in Coconut source)
class _GroupStarted(_coconut_union__Step, _coconut.NamedTuple("_GroupStarted", [("path", 'Path')]), _coconut.union_variant):  #535 (line in Coconut source)
    __slots__ = ()  #535 (line in Coconut source)
    _coconut_is_data = True  #535 (line in Coconut source)
    __match_args__ = ('path',)  #535 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #535 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #535 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #535 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #535 (line in Coconut source)
    def __eq__(self, other):  #535 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #535 (line in Coconut source)
    def __hash__(self):  #535 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #535 (line in Coconut source)
    if not TYPE_CHECKING:  #535 (line in Coconut source)
        path: Path  #535 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #535 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #535 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #535 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #535 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #535 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #535 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #535 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #535 (line in Coconut source)
class _GroupDone(_coconut_union__Step, _coconut.NamedTuple("_GroupDone", [("path", 'Path')]), _coconut.union_variant):  #536 (line in Coconut source)
    __slots__ = ()  #536 (line in Coconut source)
    _coconut_is_data = True  #536 (line in Coconut source)
    __match_args__ = ('path',)  #536 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #536 (line in Coconut source)
    def __eq__(self, other):  #536 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #536 (line in Coconut source)
    def __hash__(self):  #536 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #536 (line in Coconut source)
    if not TYPE_CHECKING:  #536 (line in Coconut source)
        path: Path  #536 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #536 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #536 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #536 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #536 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #536 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #536 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #536 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #536 (line in Coconut source)
class _Example(_coconut_union__Step, _coconut.NamedTuple("_Example", [("path", 'Path'), ("item", 'Item'), ("cleanups", 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]')]), _coconut.union_variant):  #537 (line in Coconut source)
    __slots__ = ()  #537 (line in Coconut source)
    _coconut_is_data = True  #537 (line in Coconut source)
    __match_args__ = ('path', 'item', 'cleanups')  #537 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #537 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #537 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #537 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #537 (line in Coconut source)
    def __eq__(self, other):  #537 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #537 (line in Coconut source)
    def __hash__(self):  #537 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #537 (line in Coconut source)
    if not TYPE_CHECKING:  #537 (line in Coconut source)
        path: Path  #537 (line in Coconut source)
        item: Item  #537 (line in Coconut source)
        cleanups: T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]  #537 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #537 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #537 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #537 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #537 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #537 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, item, cleanups,) = _coconut.data_field_getters(3)  #537 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #537 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'item', 'cleanups'))  #537 (line in Coconut source)


if TYPE_CHECKING:  #529 (line in Coconut source)
    _Step: _coconut.typing.TypeAlias = _GroupStarted | _GroupDone | _Example  #529 (line in Coconut source)
else:  #529 (line in Coconut source)
    _coconut_union__Step.__union_variants__ = (_GroupStarted, _GroupDone, _Example)  #529 (line in Coconut source)
    _coconut_union__Step.__union__ = _coconut_union__Step  #529 (line in Coconut source)
    _Step = _coconut_union__Step  #529 (line in Coconut source)

if TYPE_CHECKING:  #540 (line in Coconut source)
    _Cleanups = _coconut.TypeAliasType("_Cleanups", 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]')  # type: _coconut.typing.TypeAlias  #540 (line in Coconut source)
else:  #540 (line in Coconut source)
    _Cleanups = _coconut_type_alias('_Cleanups', 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]', _coconut.globals())  #540 (line in Coconut source)



if TYPE_CHECKING:  #543 (line in Coconut source)
    @_coconut_tco  #543 (line in Coconut source)
    def _steps(groups: T.Tuple[str, ...], cleanups: _Cleanups, tree: Tree) -> T.List[_Step]:  #543 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #543 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(Node, 2)[0] or Node) or _coconut.isinstance(tree, _coconut.unhandled_data_type(NodeWithCleanup, 2)[0] or NodeWithCleanup) or _coconut.isinstance(tree, _coconut.unhandled_data_type(Leaf, 1)[0] or Leaf):  #543 (line in Coconut source)
                pass  #543 (line in Coconut source)
            else:  #543 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #543 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #545 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #550 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #552 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #545 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[0]  #545 (line in Coconut source)
            _coconut_case_children_0 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[1]  #545 (line in Coconut source)
            return ([_GroupStarted((groups, name)),]  #546 (line in Coconut source)
                + _forest_steps(groups + (name,), cleanups, _coconut_case_children_0)  #547 (line in Coconut source)
                + [_GroupDone((groups, name)),])  #548 (line in Coconut source)
        if _coconut.isinstance(tree, NodeWithCleanup):  #550 (line in Coconut source)
            cleanup = _coconut.data_fields_tuple(_coconut.fields_of(NodeWithCleanup)(tree))[0]  #550 (line in Coconut source)
            _coconut_case_children_1 = _coconut.data_fields_tuple(_coconut.fields_of(NodeWithCleanup)(tree))[1]  #550 (line in Coconut source)
            return _forest_steps(groups, ((cleanup, True),) + cleanups, _coconut_case_children_1)  #551 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #552 (line in Coconut source)
            item = _coconut.data_fields_tuple(_coconut.fields_of(Leaf)(tree))[0]  #552 (line in Coconut source)
            return [_Example((groups, item.itemRequirement), item, cleanups),]  #553 (line in Coconut source)


        raise _coconut.NotImplementedError  #543 (line in Coconut source)
else:  #543 (line in Coconut source)
    @_coconut_tco  #543 (line in Coconut source)
    @_coconut_match_params('3 groups, cleanups, tree', {"groups": 'T.Tuple[str, ...]', "cleanups": '_Cleanups', "tree": 'Tree', "return": 'T.List[_Step]'})  #543 (line in Coconut source)
    def _steps(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #543 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #543 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #543 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #543 (line in Coconut source)
        if not _coconut_match_check_2:  #545 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #545 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #545 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #545 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #545 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Node):  #545 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Node, 'Node', 2)  # type: _coconut_matched_fields  #545 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #545 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #545 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_15[1]  #545 (line in Coconut source)
                        if not _coconut_match_kwargs:  #545 (line in Coconut source)
                            _coconut_match_check_2 = True  #545 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #545 (line in Coconut source)
                        _coconut_match_check_2 = None  #545 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_14, Node, 'Node', 2, ())  #545 (line in Coconut source)
            if _coconut_match_check_2:  #545 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #545 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #545 (line in Coconut source)
                name = _coconut_match_set_name_name  #545 (line in Coconut source)
                children = _coconut_match_set_name_children  #545 (line in Coconut source)

                return ([_GroupStarted((groups, name)),]  #546 (line in Coconut source)
                    + _forest_steps(groups + (name,), cleanups, children)  #547 (line in Coconut source)
                    + [_GroupDone((groups, name)),])  #548 (line in Coconut source)

        if not _coconut_match_check_2:  #550 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #550 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #550 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #550 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #550 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NodeWithCleanup):  #550 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #550 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #550 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_17[0]  #550 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_17[1]  #550 (line in Coconut source)
                        if not _coconut_match_kwargs:  #550 (line in Coconut source)
                            _coconut_match_check_2 = True  #550 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #550 (line in Coconut source)
                        _coconut_match_check_2 = None  #550 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, NodeWithCleanup, 'NodeWithCleanup', 2, ())  #550 (line in Coconut source)
            if _coconut_match_check_2:  #550 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #550 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #550 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #550 (line in Coconut source)
                children = _coconut_match_set_name_children  #550 (line in Coconut source)

                return _coconut_tail_call_of(_forest_steps)(groups, ((cleanup, True),) + cleanups, children)  #551 (line in Coconut source)

        if not _coconut_match_check_2:  #552 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #552 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #552 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #552 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #552 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Leaf):  #552 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #552 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #552 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_19[0]  #552 (line in Coconut source)
                        if not _coconut_match_kwargs:  #552 (line in Coconut source)
                            _coconut_match_check_2 = True  #552 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #552 (line in Coconut source)
                        _coconut_match_check_2 = None  #552 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, Leaf, 'Leaf', 1, ())  #552 (line in Coconut source)
            if _coconut_match_check_2:  #552 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #552 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #552 (line in Coconut source)
                item = _coconut_match_set_name_item  #552 (line in Coconut source)

                return [_Example((groups, item.itemRequirement), item, cleanups),]  #553 (line in Coconut source)



        if not _coconut_match_check_2:  #543 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _steps', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #543 (line in Coconut source)




def _forest_steps(  #557 (line in Coconut source)
    groups: T.Tuple[str, ...],  #558 (line in Coconut source)
    cleanups: _Cleanups,  #559 (line in Coconut source)
    forest: Forest  #560 (line in Coconut source)
    ) -> T.List[_Step]:  #561 (line in Coconut source)
    _coconut_where_not_last_0 = tuple(((cleanup, False) for cleanup, _ in cleanups))  #566 (line in Coconut source)


    return [  #562 (line in Coconut source)
        step for i, tree in enumerate(forest)  #563 (line in Coconut source)
        for step in _steps(groups, cleanups if i == len(forest) - 1 else _coconut_where_not_last_0, tree)]  #564 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forest_steps)  #557 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def _with_result(func: _coconut.typing.Callable[[ResultStatus], ResultStatus], item: Item) -> Item:  #569 (line in Coconut source)
    """item, but with a different result."""  #570 (line in Coconut source)
    return _coconut_tail_call_of(item._replace)(itemExample=lambda params, hook:  #571 (line in Coconut source)
        ((fmap)(lambda result: Result(result.resultInfo, func(result.resultStatus)),  #573 (line in Coconut source)
        item.itemExample(params, hook))))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_result)  #569 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def _fail_with(reason: str, status: ResultStatus) -> ResultStatus:  #577 (line in Coconut source)
    if (isinstance)(status, Failure):  #578 (line in Coconut source)
        return status  #578 (line in Coconut source)
    return _coconut_tail_call_of(Failure)(nothing, Reason(reason))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_with)  #577 (line in Coconut source)


if TYPE_CHECKING:  #581 (line in Coconut source)
    @_coconut_tco  #581 (line in Coconut source)
    def _fail_pending(status: ResultStatus) -> ResultStatus:  #581 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #583 (line in Coconut source)
        if _coconut.isinstance(status, Pending):  #583 (line in Coconut source)
            location = _coconut.data_fields_tuple(_coconut.fields_of(Pending)(status))[0]  #583 (line in Coconut source)
            return Failure(  #583 (line in Coconut source)
                location, Reason("item is pending; failing due to --fail-on=pending"))  #584 (line in Coconut source)
        return status  #586 (line in Coconut source)


else:  #581 (line in Coconut source)
    @_coconut_tco  #581 (line in Coconut source)
    @_coconut_match_params('0 status', {"status": 'ResultStatus', "return": 'ResultStatus'})  #581 (line in Coconut source)
    def _fail_pending(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #581 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #581 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #581 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #581 (line in Coconut source)
        if not _coconut_match_check_3:  #583 (line in Coconut source)
            if _coconut_match_args_len == 1:  #583 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #583 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Pending):  #583 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #583 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #583 (line in Coconut source)
                        _coconut_match_set_name_location = _coconut_match_temp_21[0]  #583 (line in Coconut source)
                        if not _coconut_match_kwargs:  #583 (line in Coconut source)
                            _coconut_match_check_3 = True  #583 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #583 (line in Coconut source)
                        _coconut_match_check_3 = None  #583 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_20, Pending, 'Pending', 2, ())  #583 (line in Coconut source)
            if _coconut_match_check_3:  #583 (line in Coconut source)
                location = _coconut_match_set_name_location  #583 (line in Coconut source)

                return _coconut_tail_call_of(Failure)(  #583 (line in Coconut source)
                    location, Reason("item is pending; failing due to --fail-on=pending"))  #584 (line in Coconut source)

        if not _coconut_match_check_3:  #586 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)):  #586 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #586 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_22  #586 (line in Coconut source)
                if not _coconut_match_kwargs:  #586 (line in Coconut source)
                    _coconut_match_check_3 = True  #586 (line in Coconut source)
            if _coconut_match_check_3:  #586 (line in Coconut source)
                status = _coconut_match_set_name_status  #586 (line in Coconut source)

                return status  #586 (line in Coconut source)



        if not _coconut_match_check_3:  #581 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fail_pending', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #581 (line in Coconut source)




@_coconut_tco  #589 (line in Coconut source)
def _prepare_item(config: Config, item: Item) -> Item:  #589 (line in Coconut source)
    """item, as the options that make things fail say, and with a description."""  #590 (line in Coconut source)
    problems = [(  #591 (line in Coconut source)
            config.configFailOnEmptyDescription and not item.itemRequirement,  #593 (line in Coconut source)
            _coconut_partial(_fail_with,  #594 (line in Coconut source)
                "item has no description; failing due to --fail-on=empty-description")), (  #595 (line in Coconut source)
            config.configFailOnFocused and item.itemIsFocused,  #599 (line in Coconut source)
            _coconut_partial(_fail_with, "item is focused; failing due to --fail-on=focused")),  #600 (line in Coconut source)
        (config.configFailOnPending, _fail_pending)]  #602 (line in Coconut source)
    named = item._replace(  #604 (line in Coconut source)
        itemRequirement=item.itemRequirement or "(unspecified behavior)")  #605 (line in Coconut source)
    checked = reduce(  #607 (line in Coconut source)
        lambda x, func: _with_result(func, x),  #608 (line in Coconut source)
        [func for applies, func in problems if applies],  #609 (line in Coconut source)
        named)  #610 (line in Coconut source)
    if config.configDryRun:  #614 (line in Coconut source)
        return _coconut_tail_call_of(checked._replace)(itemExample=const(IO.__pure__(Result("", Success()))))  #613 (line in Coconut source)
    return checked  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepare_item)  #589 (line in Coconut source)


def _selected(config: Config, path: Path, item: Item) -> bool:  #619 (line in Coconut source)
    """Whether to run item."""  #620 (line in Coconut source)
    return item.itemIsFocused and all((pred(path) for pred in config.configFilterPredicate)) and not any(  #621 (line in Coconut source)
        (pred(path) for pred in config.configSkipPredicate))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selected)  #619 (line in Coconut source)


if TYPE_CHECKING:  #626 (line in Coconut source)
    @_coconut_tco  #626 (line in Coconut source)
    def _shuffle_tree(rng: _random.Random, tree: Tree) -> Tree:  #626 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #628 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #629 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #628 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[0]  #628 (line in Coconut source)
            _coconut_case_children_2 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[1]  #628 (line in Coconut source)
            return Node(name, _shuffle(rng, _coconut_case_children_2))  #628 (line in Coconut source)
        if _coconut.isinstance(tree, NodeWithCleanup):  #629 (line in Coconut source)
            cleanup = _coconut.data_fields_tuple(_coconut.fields_of(NodeWithCleanup)(tree))[0]  #629 (line in Coconut source)
            _coconut_case_children_3 = _coconut.data_fields_tuple(_coconut.fields_of(NodeWithCleanup)(tree))[1]  #629 (line in Coconut source)
            return NodeWithCleanup(  #629 (line in Coconut source)
                cleanup, _shuffle(rng, _coconut_case_children_3))  #630 (line in Coconut source)
        leaf = tree  #632 (line in Coconut source)
        return leaf  #632 (line in Coconut source)


else:  #626 (line in Coconut source)
    @_coconut_tco  #626 (line in Coconut source)
    @_coconut_match_params('2 rng, tree', {"rng": '_random.Random', "tree": 'Tree', "return": 'Tree'})  #626 (line in Coconut source)
    def _shuffle_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #626 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #626 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #626 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #626 (line in Coconut source)
        if not _coconut_match_check_4:  #628 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rng" not in _coconut_match_kwargs):  #628 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_args[0]  #628 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #628 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Node):  #628 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Node, 'Node', 2)  # type: _coconut_matched_fields  #628 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #628 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #628 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_24[1]  #628 (line in Coconut source)
                        if not _coconut_match_kwargs:  #628 (line in Coconut source)
                            _coconut_match_check_4 = True  #628 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #628 (line in Coconut source)
                        _coconut_match_check_4 = None  #628 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_23, Node, 'Node', 2, ())  #628 (line in Coconut source)
            if _coconut_match_check_4:  #628 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #628 (line in Coconut source)
                name = _coconut_match_set_name_name  #628 (line in Coconut source)
                children = _coconut_match_set_name_children  #628 (line in Coconut source)

                return _coconut_tail_call_of(Node)(name, _shuffle(rng, children))  #628 (line in Coconut source)

        if not _coconut_match_check_4:  #629 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rng" not in _coconut_match_kwargs):  #629 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_args[0]  #629 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #629 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, NodeWithCleanup):  #629 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #629 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #629 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_26[0]  #629 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_26[1]  #629 (line in Coconut source)
                        if not _coconut_match_kwargs:  #629 (line in Coconut source)
                            _coconut_match_check_4 = True  #629 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #629 (line in Coconut source)
                        _coconut_match_check_4 = None  #629 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_25, NodeWithCleanup, 'NodeWithCleanup', 2, ())  #629 (line in Coconut source)
            if _coconut_match_check_4:  #629 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #629 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #629 (line in Coconut source)
                children = _coconut_match_set_name_children  #629 (line in Coconut source)

                return _coconut_tail_call_of(NodeWithCleanup)(  #629 (line in Coconut source)
                    cleanup, _shuffle(rng, children))  #630 (line in Coconut source)

        if not _coconut_match_check_4:  #632 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)):  #632 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #632 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_match_temp_27  #632 (line in Coconut source)
                if not _coconut_match_kwargs:  #632 (line in Coconut source)
                    _coconut_match_check_4 = True  #632 (line in Coconut source)
            if _coconut_match_check_4:  #632 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #632 (line in Coconut source)

                return leaf  #632 (line in Coconut source)



        if not _coconut_match_check_4:  #626 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shuffle_tree', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #626 (line in Coconut source)




def _shuffle(rng: _random.Random, forest: Forest) -> Forest:  #635 (line in Coconut source)
    return tuple((_shuffle_tree(rng, tree) for tree in rng.sample(forest, len(forest))))  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shuffle)  #635 (line in Coconut source)


@_coconut_tco  #639 (line in Coconut source)
def _prepare(config: Config, seed: int, forest: Forest) -> Forest:  #639 (line in Coconut source)
    """The examples to run, in order."""  #640 (line in Coconut source)
    _coconut_where_prepared_0 = tuple((_map_items(_coconut_partial(_prepare_item, config), tree) for tree in forest))  #644 (line in Coconut source)
    _coconut_where_focused_0 = _coconut_where_prepared_0 if config.configFocusedOnly else _focus_forest(_coconut_where_prepared_0)  #645 (line in Coconut source)
    _coconut_where_selected_0 = _filter_forest(_coconut_partial(_selected, config), (), _coconut_where_focused_0)  #646 (line in Coconut source)


    if config.configRandomize:  #642 (line in Coconut source)
        return _coconut_tail_call_of(_shuffle)(_random.Random(seed), _coconut_where_selected_0)  #642 (line in Coconut source)
    return _coconut_where_selected_0  #642 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepare)  #639 (line in Coconut source)


@do  #649 (line in Coconut source)
async def _timed(action: IO[Result]) -> IO[(_coconut.typing.Tuple[float, Result])]:  #650 (line in Coconut source)
    start = await IO(_time.monotonic)  #651 (line in Coconut source)
    result = await safeEvaluate(action)  #652 (line in Coconut source)
    end = await IO(_time.monotonic)  #653 (line in Coconut source)
    return pure((end - start, result))  #654 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #649 (line in Coconut source)


if TYPE_CHECKING:  #657 (line in Coconut source)
    _Timed = _coconut.TypeAliasType("_Timed", '(_coconut.typing.Tuple[float, Result])')  # type: _coconut.typing.TypeAlias  #657 (line in Coconut source)
else:  #657 (line in Coconut source)
    _Timed = _coconut_type_alias('_Timed', '(_coconut.typing.Tuple[float, Result])', _coconut.globals())  #657 (line in Coconut source)



@_coconut_tco  #660 (line in Coconut source)
def _start_job(sem: QSem, params: Params, step: _Example) -> IO[Async[_Timed]]:  #660 (line in Coconut source)
    return _coconut_tail_call_of(async_)(  #661 (line in Coconut source)
        bracket_(  #662 (line in Coconut source)
            waitQSem(sem),  #663 (line in Coconut source)
            signalQSem(sem),  #664 (line in Coconut source)
            _timed(step.item.itemExample(params, _no_hook))))  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_job)  #660 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def _no_hook(run: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[T.Any]:  #670 (line in Coconut source)
    return _coconut_tail_call_of(run)(())  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_hook)  #670 (line in Coconut source)


if TYPE_CHECKING:  #673 (line in Coconut source)
    @_coconut_tco  #673 (line in Coconut source)
    def _merged(result: Result, cleanup: ResultStatus) -> Result:  #673 (line in Coconut source)
        """A result, after a cleanup's."""  #673 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #673 (line in Coconut source)
            if _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Success, 0)[0] or Success) or _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Pending, 2)[0] or Pending) and _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Failure, 2)[0] or Failure):  #673 (line in Coconut source)
                pass  #673 (line in Coconut source)
            elif _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Pending, 2)[0] or Pending):  #673 (line in Coconut source)
                _coconut.match_unhandled(cleanup)  #673 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #673 (line in Coconut source)
                    pass  #673 (line in Coconut source)
                else:  #673 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #673 (line in Coconut source)
            elif _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Failure, 2)[0] or Failure):  #673 (line in Coconut source)
                _coconut.match_unhandled(cleanup)  #673 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(cleanup))[1]  #673 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #673 (line in Coconut source)
                    pass  #673 (line in Coconut source)
                else:  #673 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #673 (line in Coconut source)
            else:  #673 (line in Coconut source)
                _coconut.match_unhandled(cleanup)  #673 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #673 (line in Coconut source)
                    pass  #673 (line in Coconut source)
                else:  #673 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #673 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Success, 'Success', 0)  # type: _coconut_matched_fields  #676 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #677 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #677 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #678 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #678 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Error, 'Error', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #683 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Success, _coconut.typing.cast(Success, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #676 (line in Coconut source)
        if _coconut.is_instance(cleanup, _coconut_case_instance_0):  #676 (line in Coconut source)
            return result  #676 (line in Coconut source)
        if _coconut.isinstance(result, Result) and _coconut.bool():  #677 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(result))[1]  #677 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Failure)  #677 (line in Coconut source)
            _coconut_case_result_0 = result  #677 (line in Coconut source)
            return _coconut_case_result_0  #677 (line in Coconut source)
        _coconut_case_item_2 = result  #678 (line in Coconut source)
        if _coconut.isinstance(cleanup, Pending) and _coconut.bool():  #678 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Result)  #678 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(_coconut_case_item_2))[1]  #678 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Pending)  #678 (line in Coconut source)
            _coconut_case_result_1 = _coconut_case_item_2  #678 (line in Coconut source)
            return _coconut_case_result_1  #678 (line in Coconut source)
        if _coconut.isinstance(result, Result) and _coconut.isinstance(cleanup, Failure) and _coconut.bool():  #679 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(cleanup))[1]  #679 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Error)  #679 (line in Coconut source)
            _coconut_case_info_0 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(result))[0]  #679 (line in Coconut source)
            location = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(cleanup))[0]  #679 (line in Coconut source)
            preface = _coconut.data_fields_tuple(_coconut.fields_of(Error)(_coconut_case_item_4))[0]  #679 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Error)(_coconut_case_item_4))[1]  #679 (line in Coconut source)
            return Result(  #680 (line in Coconut source)
                _coconut_case_info_0, Failure(location, Error((alt)(preface, Just("in afterAll-hook:")), exc)))  #681 (line in Coconut source)
        if _coconut.isinstance(result, Result):  #683 (line in Coconut source)
            status = _coconut_sentinel  #683 (line in Coconut source)
            _coconut_case_info_1 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(result))[0]  #683 (line in Coconut source)
            return Result(_coconut_case_info_1, status)  #683 (line in Coconut source)


        raise _coconut.NotImplementedError  #673 (line in Coconut source)
else:  #673 (line in Coconut source)
    @_coconut_tco  #673 (line in Coconut source)
    @_coconut_match_params('2 result, cleanup', {"result": 'Result', "cleanup": 'ResultStatus', "return": 'Result'})  #673 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #673 (line in Coconut source)
        """A result, after a cleanup's."""  #673 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #673 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #673 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #673 (line in Coconut source)
        if not _coconut_match_check_5:  #676 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #676 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[0]  #676 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #676 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Success):  #676 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Success, 'Success', 0)  # type: _coconut_matched_fields  #676 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #676 (line in Coconut source)
                        if not _coconut_match_kwargs:  #676 (line in Coconut source)
                            _coconut_match_check_5 = True  #676 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #676 (line in Coconut source)
                        _coconut_match_check_5 = None  #676 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_28, Success, 'Success', 0, ())  #676 (line in Coconut source)
            if _coconut_match_check_5:  #676 (line in Coconut source)
                result = _coconut_match_set_name_result  #676 (line in Coconut source)

                return result  #676 (line in Coconut source)

        if not _coconut_match_check_5:  #677 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #677 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[0]  #677 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #677 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Result):  #677 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Result, 'Result', 2)  # type: _coconut_matched_fields  #677 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #677 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31[1]  #677 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_32, Failure):  #677 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #677 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #677 (line in Coconut source)
                                if not _coconut_match_kwargs:  #677 (line in Coconut source)
                                    _coconut_match_check_5 = True  #677 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #677 (line in Coconut source)
                                _coconut_match_check_5 = None  #677 (line in Coconut source)
                                _coconut_match_left_out_5 = (_coconut_match_temp_32, Failure, 'Failure', 2, ())  #677 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #677 (line in Coconut source)
                        _coconut_match_check_5 = None  #677 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_30, Result, 'Result', 2, ())  #677 (line in Coconut source)
            if _coconut_match_check_5:  #677 (line in Coconut source)
                result = _coconut_match_set_name_result  #677 (line in Coconut source)

                return result  #677 (line in Coconut source)

        if not _coconut_match_check_5:  #678 (line in Coconut source)
            if not TYPE_CHECKING:  #678 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Result)) if _coconut_match_args_len == 2 else False  #678 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #678 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #678 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[0]  #678 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #678 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #678 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_34, Result)) and (_coconut.isinstance(_coconut_match_temp_35, Pending)):  #678 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Result, 'Result', 2)  # type: _coconut_matched_fields  #678 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #678 (line in Coconut source)
                        if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_37 is not None):  #678 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_36[1]  #678 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_38, Pending):  #678 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #678 (line in Coconut source)
                                if _coconut_match_temp_39 is not None:  #678 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #678 (line in Coconut source)
                                        _coconut_match_check_5 = True  #678 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #678 (line in Coconut source)
                                    _coconut_match_check_5 = None  #678 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_38, Pending, 'Pending', 2, ())  #678 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #678 (line in Coconut source)
                            _coconut_match_check_5 = None  #678 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_34, Result, 'Result', 2, ())  #678 (line in Coconut source)
                if _coconut_match_check_5:  #678 (line in Coconut source)
                    result = _coconut_match_set_name_result  #678 (line in Coconut source)

                    return result  #678 (line in Coconut source)

        if not _coconut_match_check_5:  #679 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #679 (line in Coconut source)
                if _coconut_match_args_len == 2:  #679 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #679 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1]  #679 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_40, Result)) and (_coconut.isinstance(_coconut_match_temp_41, Failure)):  #679 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Result, 'Result', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
                        if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #679 (line in Coconut source)
                            _coconut_match_set_name_info = _coconut_match_temp_42[0]  #679 (line in Coconut source)
                            _coconut_match_set_name_location = _coconut_match_temp_43[0]  #679 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43[1]  #679 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_44, Error):  #679 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Error, 'Error', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
                                if _coconut_match_temp_45 is not None:  #679 (line in Coconut source)
                                    _coconut_match_set_name_preface = _coconut_match_temp_45[0]  #679 (line in Coconut source)
                                    _coconut_match_set_name_exc = _coconut_match_temp_45[1]  #679 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #679 (line in Coconut source)
                                        _coconut_match_check_5 = True  #679 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #679 (line in Coconut source)
                                    _coconut_match_check_5 = None  #679 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_44, Error, 'Error', 2, ())  #679 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #679 (line in Coconut source)
                            _coconut_match_check_5 = None  #679 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_40, Result, 'Result', 2, ())  #679 (line in Coconut source)
                if _coconut_match_check_5:  #679 (line in Coconut source)
                    info = _coconut_match_set_name_info  #679 (line in Coconut source)
                    location = _coconut_match_set_name_location  #679 (line in Coconut source)
                    preface = _coconut_match_set_name_preface  #679 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #679 (line in Coconut source)

                    return _coconut_tail_call_of(Result)(  #680 (line in Coconut source)
                        info, Failure(location, Error((alt)(preface, Just("in afterAll-hook:")), exc)))  #681 (line in Coconut source)

        if not _coconut_match_check_5:  #683 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #683 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #683 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #683 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Result):  #683 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Result, 'Result', 2)  # type: _coconut_matched_fields  #683 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_47  #683 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #683 (line in Coconut source)
                        _coconut_match_set_name_info = _coconut_match_temp_48[0]  #683 (line in Coconut source)
                        if not _coconut_match_kwargs:  #683 (line in Coconut source)
                            _coconut_match_check_5 = True  #683 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #683 (line in Coconut source)
                        _coconut_match_check_5 = None  #683 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_46, Result, 'Result', 2, ())  #683 (line in Coconut source)
            if _coconut_match_check_5:  #683 (line in Coconut source)
                info = _coconut_match_set_name_info  #683 (line in Coconut source)
                status = _coconut_match_set_name_status  #683 (line in Coconut source)

                return _coconut_tail_call_of(Result)(info, status)  #683 (line in Coconut source)



        if not _coconut_match_check_5:  #673 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merged', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #673 (line in Coconut source)




@do  #686 (line in Coconut source)
async def _clean_up(  #687 (line in Coconut source)
    fail_fast: bool,  #688 (line in Coconut source)
    timed: _Timed,  #689 (line in Coconut source)
    cleanup: (_coconut.typing.Tuple[IO[T.Any], bool])  #690 (line in Coconut source)
    ) -> IO[_Timed]:  #691 (line in Coconut source)
    """Runs a cleanup after an example, if it's the last one to run in the group."""  #692 (line in Coconut source)
    action, is_last = cleanup  #693 (line in Coconut source)
    seconds, result = timed  #694 (line in Coconut source)
    if not is_last and not (fail_fast and (isinstance)(result.resultStatus, Failure)):  #695 (line in Coconut source)
        return pure(timed)  #696 (line in Coconut source)
    more_seconds, cleaned = await _timed((fmap)(const(Result("", Success())), action))  #697 (line in Coconut source)
    return pure((seconds + more_seconds, _merged(result, cleaned.resultStatus)))  #698 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean_up)  #686 (line in Coconut source)


if TYPE_CHECKING:  #701 (line in Coconut source)
    @_coconut_tco  #701 (line in Coconut source)
    def _located(item: Item, status: ResultStatus) -> ResultStatus:  #701 (line in Coconut source)
        """A failure that doesn't know where it is happened where the example is."""  #701 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #704 (line in Coconut source)
        if _coconut.isinstance(status, Failure):  #704 (line in Coconut source)
            location = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(status))[0]  #704 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(status))[1]  #704 (line in Coconut source)
            return Failure(  #704 (line in Coconut source)
                (alt)  #705 (line in Coconut source)
                (  #704 (line in Coconut source)
                location, item.itemLocation), reason)  #705 (line in Coconut source)
        return status  #707 (line in Coconut source)


else:  #701 (line in Coconut source)
    @_coconut_tco  #701 (line in Coconut source)
    @_coconut_match_params('0 item, status', {"item": 'Item', "status": 'ResultStatus', "return": 'ResultStatus'})  #701 (line in Coconut source)
    def _located(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #701 (line in Coconut source)
        """A failure that doesn't know where it is happened where the example is."""  #701 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #701 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #701 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #701 (line in Coconut source)
        if not _coconut_match_check_6:  #704 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("item" not in _coconut_match_kwargs):  #704 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[0]  #704 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #704 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Failure):  #704 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #704 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #704 (line in Coconut source)
                        _coconut_match_set_name_location = _coconut_match_temp_50[0]  #704 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_50[1]  #704 (line in Coconut source)
                        if not _coconut_match_kwargs:  #704 (line in Coconut source)
                            _coconut_match_check_6 = True  #704 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #704 (line in Coconut source)
                        _coconut_match_check_6 = None  #704 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_49, Failure, 'Failure', 2, ())  #704 (line in Coconut source)
            if _coconut_match_check_6:  #704 (line in Coconut source)
                item = _coconut_match_set_name_item  #704 (line in Coconut source)
                location = _coconut_match_set_name_location  #704 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #704 (line in Coconut source)

                return _coconut_tail_call_of(Failure)(  #704 (line in Coconut source)
                    (alt)  #705 (line in Coconut source)
                    (  #704 (line in Coconut source)
                    location, item.itemLocation), reason)  #705 (line in Coconut source)

        if not _coconut_match_check_6:  #707 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #707 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #707 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_51  #707 (line in Coconut source)
                if not _coconut_match_kwargs:  #707 (line in Coconut source)
                    _coconut_match_check_6 = True  #707 (line in Coconut source)
            if _coconut_match_check_6:  #707 (line in Coconut source)
                status = _coconut_match_set_name_status  #707 (line in Coconut source)

                return status  #707 (line in Coconut source)



        if not _coconut_match_check_6:  #701 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _located', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #701 (line in Coconut source)




@_coconut_tco  #710 (line in Coconut source)
def _params(config: Config, seed: int) -> Params:  #710 (line in Coconut source)
    """How to run properties."""  #711 (line in Coconut source)
    return _coconut_tail_call_of(Params)(stdArgs._replace(seed=seed, **{name: n for name, option in [  #712 (line in Coconut source)
        ("maxSuccess", config.configQuickCheckMaxSuccess),  #713 (line in Coconut source)
        ("maxDiscardRatio", config.configQuickCheckMaxDiscardRatio),  #714 (line in Coconut source)
        ("maxSize", config.configQuickCheckMaxSize),  #715 (line in Coconut source)
        ("maxShrinks", config.configQuickCheckMaxShrinks)  #716 (line in Coconut source)
        ] for n in option}))  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params)  #710 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def _format_config(  #720 (line in Coconut source)
    config: Config,  #721 (line in Coconut source)
    seed: int,  #722 (line in Coconut source)
    total: int,  #723 (line in Coconut source)
    results: T.Any  #724 (line in Coconut source)
    ) -> FormatConfig:  #725 (line in Coconut source)
    """What the formatter gets, which depends on what the terminal can do."""  #726 (line in Coconut source)
    env = _os.environ  #727 (line in Coconut source)
    github = env.get("GITHUB_ACTIONS") == "true"  #728 (line in Coconut source)
    terminal = _sys.stdout.isatty()  #729 (line in Coconut source)
    color = next(  #730 (line in Coconut source)
        iter(config.configColorMode), github or (terminal and "NO_COLOR" not in env))  #731 (line in Coconut source)
    encoding = (getattr(_sys.stdout, "encoding", None) or "").lower()  #733 (line in Coconut source)
    return _coconut_tail_call_of(FormatConfig)(  #734 (line in Coconut source)
        write=_write,  #735 (line in Coconut source)
        results=results,  #736 (line in Coconut source)
        startTime=_time.monotonic(),  #737 (line in Coconut source)
        startCPUTime=_time.process_time(),  #738 (line in Coconut source)
        useColor=color,  #739 (line in Coconut source)
        reportProgress=color and terminal and not github,  #740 (line in Coconut source)
        outputUnicode=next(iter(config.configUnicodeMode), encoding.startswith("utf")),  #741 (line in Coconut source)
        useDiff=config.configDiff,  #742 (line in Coconut source)
        diffContext=config.configDiffContext,  #743 (line in Coconut source)
        printTimes=config.configTimes,  #744 (line in Coconut source)
        printCpuTime=config.configPrintCpuTime,  #745 (line in Coconut source)
        usedSeed=seed,  #746 (line in Coconut source)
        expectedTotalCount=total,  #747 (line in Coconut source)
        expertMode=config.configExpertMode)  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_config)  #720 (line in Coconut source)


def _write(text: str) -> Unit:  #752 (line in Coconut source)
    _sys.stdout.write(text)  #753 (line in Coconut source)
    _sys.stdout.flush()  #754 (line in Coconut source)
    return ()  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #752 (line in Coconut source)


class _Run(_coconut.NamedTuple("_Run", [("formatter", 'Formatter'), ("format_config", 'FormatConfig'), ("params", 'Params'), ("fail_fast", 'bool'), ("jobs", 'T.Mapping[int, Async[_Timed]]')])):  #758 (line in Coconut source)
    """A run of a spec, with the examples that are already running, by their steps' numbers."""  #765 (line in Coconut source)

    __slots__ = ()  #758 (line in Coconut source)
    _coconut_is_data = True  #758 (line in Coconut source)
    __match_args__ = ('formatter', 'format_config', 'params', 'fail_fast', 'jobs')  #758 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #758 (line in Coconut source)
    def __eq__(self, other):  #758 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #758 (line in Coconut source)
    def __hash__(self):  #758 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #758 (line in Coconut source)
    if not TYPE_CHECKING:  #758 (line in Coconut source)
        formatter: Formatter  #758 (line in Coconut source)
        format_config: FormatConfig  #758 (line in Coconut source)
        params: Params  #758 (line in Coconut source)
        fail_fast: bool  #758 (line in Coconut source)
        jobs: T.Mapping[int, Async[_Timed]]  #758 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #758 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #758 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #758 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #758 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #758 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter, format_config, params, fail_fast, jobs,) = _coconut.data_field_getters(5)  #758 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #758 (line in Coconut source)

    @_coconut_tco  #767 (line in Coconut source)
    def format(self, action: _F.FormatM[T.Any]) -> IO[T.Any]:  #767 (line in Coconut source)
        return _coconut_tail_call_of(action.runFormatM)(  #767 (line in Coconut source)
            self.format_config)  #768 (line in Coconut source)


    if TYPE_CHECKING:  #771 (line in Coconut source)
        @_coconut_tco  #771 (line in Coconut source)
        def step(self, i: int, step: _Step) -> IO[bool]:  #771 (line in Coconut source)
            """Does a step, and says whether to stop after it."""  #771 (line in Coconut source)

            if _coconut.isinstance(step, _GroupStarted):  #774 (line in Coconut source)
                _coconut_case_path_0 = step.path  #775 (line in Coconut source)
                return ((seqM)(self.format(self.formatter.formatterGroupStarted(_coconut_case_path_0)), pure(False)))  #775 (line in Coconut source)
            if _coconut.isinstance(step, _GroupDone):  #777 (line in Coconut source)
                _coconut_case_path_1 = step.path  #778 (line in Coconut source)
                return ((seqM)(self.format(self.formatter.formatterGroupDone(_coconut_case_path_1)), pure(False)))  #778 (line in Coconut source)
            example = step  #780 (line in Coconut source)
            return self.example(i, example)  #780 (line in Coconut source)

    else:  #771 (line in Coconut source)
        @_coconut_tco  #771 (line in Coconut source)
        @_coconut_match_params('3 self, i, step', {"i": 'int', "step": '_Step', "return": 'IO[bool]'}, classdict=_coconut.locals())  #771 (line in Coconut source)
        def step(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #771 (line in Coconut source)
            """Does a step, and says whether to stop after it."""  #771 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #771 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #771 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #771 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #771 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #771 (line in Coconut source)
            if not _coconut_match_check_7:  #774 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("self" not in _coconut_match_kwargs):  #774 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #774 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[2]  #774 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, _GroupStarted):  #774 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is _GroupStarted and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, _GroupStarted, '_GroupStarted', 1)  #774 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #774 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_53[0]  #774 (line in Coconut source)
                            if not _coconut_match_kwargs:  #774 (line in Coconut source)
                                _coconut_match_check_7 = True  #774 (line in Coconut source)
                if _coconut_match_check_7:  #774 (line in Coconut source)
                    self = _coconut_match_set_name_self  #774 (line in Coconut source)
                    path = _coconut_match_set_name_path  #774 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(self.format(self.formatter.formatterGroupStarted(path)), pure(False))  #775 (line in Coconut source)

            if not _coconut_match_check_7:  #777 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("self" not in _coconut_match_kwargs):  #777 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #777 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[2]  #777 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, _GroupDone):  #777 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is _GroupDone and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, _GroupDone, '_GroupDone', 1)  #777 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #777 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_55[0]  #777 (line in Coconut source)
                            if not _coconut_match_kwargs:  #777 (line in Coconut source)
                                _coconut_match_check_7 = True  #777 (line in Coconut source)
                if _coconut_match_check_7:  #777 (line in Coconut source)
                    self = _coconut_match_set_name_self  #777 (line in Coconut source)
                    path = _coconut_match_set_name_path  #777 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(self.format(self.formatter.formatterGroupDone(path)), pure(False))  #778 (line in Coconut source)

            if not _coconut_match_check_7:  #780 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #780 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #780 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #780 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #780 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_56  #780 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_57  #780 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_58  #780 (line in Coconut source)
                    if not _coconut_match_kwargs:  #780 (line in Coconut source)
                        _coconut_match_check_7 = True  #780 (line in Coconut source)
                if _coconut_match_check_7:  #780 (line in Coconut source)
                    self = _coconut_match_set_name_self  #780 (line in Coconut source)
                    i = _coconut_match_set_name_i  #780 (line in Coconut source)
                    example = _coconut_match_set_name_example  #780 (line in Coconut source)

                    return _coconut_tail_call_of(self.example)(i, example)  #780 (line in Coconut source)


            if _coconut_match_check_7 is False:  #771 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def step', _coconut_match_args, _coconut_match_kwargs)  #771 (line in Coconut source)




    @do  #782 (line in Coconut source)
    async def example(self, i: int, step: T.Any) -> IO[bool]:  #783 (line in Coconut source)
        path, item, cleanups = step  #784 (line in Coconut source)
        await self.format(self.formatter.formatterItemStarted(path))  #785 (line in Coconut source)
        ran: _Timed = await (  #786 (line in Coconut source)
            wait(self.jobs[i])  #787 (line in Coconut source)
            if i in self.jobs  #788 (line in Coconut source)
            else _timed(item.itemExample(self.params, _no_hook)))  #789 (line in Coconut source)
        seconds, result = await foldM(_coconut_partial(_clean_up, self.fail_fast), ran, cleanups)  #791 (line in Coconut source)
        done = _F.Item(  #792 (line in Coconut source)
            item.itemLocation,  #793 (line in Coconut source)
            seconds,  #794 (line in Coconut source)
            result.resultInfo,  #795 (line in Coconut source)
            _located(item, result.resultStatus))  #796 (line in Coconut source)
        await modifyIORef(self.format_config.results, (_coconut_complex_partial(_coconut.operator.add, {1: ((path, done),)}, 2, ())))  #798 (line in Coconut source)
        await self.format(self.formatter.formatterItemDone(path, done))  #799 (line in Coconut source)
        return pure(self.fail_fast and (isinstance)(result.resultStatus, Failure))  #800 (line in Coconut source)


    @_coconut_tco  #802 (line in Coconut source)
    def all(self, steps: T.List[_Step]) -> IO[T.Any]:  #802 (line in Coconut source)
        """Does all of the steps, until one says to stop."""  #803 (line in Coconut source)
        return _coconut_tail_call_of(loopM)(lambda i: pure(Right(())) if i == len(steps) else (  #804 (line in Coconut source)
            (fmap)(lambda stop: Right(()) if stop else Left(i + 1), self.step(i, steps[i]))), 0)  #805 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter', 'format_config', 'params', 'fail_fast', 'jobs'))  #804 (line in Coconut source)

@do  #809 (line in Coconut source)
async def runSpecForest(forest: Forest, config: Config) -> IO[T.List[(_coconut.typing.Tuple[Path, _F.Item])]]:  #810 (line in Coconut source)
    """
    runSpecForest :: [SpecTree ()] -> Config -> IO SpecResult
    """  #813 (line in Coconut source)
    seed = (await IO(  #814 (line in Coconut source)
        lambda: _random.randrange(2**31)) if  #815 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next(iter(config.configSeed), None)) is None else __coconut_none_coalesce_0__)  #814 (line in Coconut source)
    steps = _forest_steps((), (), _prepare(config, seed, forest))  #817 (line in Coconut source)
    examples = {i: step for i, step in enumerate(steps) if (isinstance)(step, _Example)}  #818 (line in Coconut source)
    if config.configFailOnEmpty and not examples and _items(forest):  #819 (line in Coconut source)
        await IO(  #820 (line in Coconut source)
            lambda: _sys.stderr.write(  #821 (line in Coconut source)
                "all spec items have been filtered; failing due to --fail-on=empty\n"))  #822 (line in Coconut source)
        await exitFailure  #825 (line in Coconut source)
    results: T.Any = await newIORef(())  #826 (line in Coconut source)
    format_config = await IO(lambda: _format_config(config, seed, len(examples), results))  #827 (line in Coconut source)
    formatter = next(iter(config.configFormatter), checks)  #828 (line in Coconut source)
    params = _params(config, seed)  #829 (line in Coconut source)
    sem = await newQSem(  #830 (line in Coconut source)
        max(1, next(iter(config.configConcurrentJobs), _os.cpu_count() or 1)))  #831 (line in Coconut source)
    parallel = {  #833 (line in Coconut source)
        i: step  #834 (line in Coconut source)
        for i, step in examples.items()  #835 (line in Coconut source)
        if step.item.itemIsParallelizable == Just(True)}  #836 (line in Coconut source)
    started = {i: await _start_job(sem, params, step) for i, step in parallel.items()}  #838 (line in Coconut source)
    run = _Run(formatter, format_config, params, config.configFailFast, started)  #839 (line in Coconut source)
    await run.format(formatter.formatterStarted)  #840 (line in Coconut source)
    await (  #841 (line in Coconut source)
        (finally_)(  #844 (line in Coconut source)
        (finally_)(  #843 (line in Coconut source)
        run.all(steps),  #842 (line in Coconut source)
        cancelMany(started.values())),  #843 (line in Coconut source)
        run.format(formatter.formatterDone)))  #844 (line in Coconut source)
    finished = await readIORef(results)  #846 (line in Coconut source)
    failed = [path for path, item in finished if (isinstance)(item.itemResult, Failure)]  #847 (line in Coconut source)
    await mapM_(  #848 (line in Coconut source)
        lambda path: IO(lambda: _write_report(path, _Report(seed, failed))),  #849 (line in Coconut source)
        config.configFailureReport)  #850 (line in Coconut source)
    return pure(list(finished))  #852 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSpecForest)  #809 (line in Coconut source)


def _summary(results: _coconut.typing.Iterable[(_coconut.typing.Tuple[Path, _F.Item])]) -> Summary:  #855 (line in Coconut source)
    _coconut_where_items_0 = [item for _, item in results]  #859 (line in Coconut source)


    return Summary(  #856 (line in Coconut source)
        len(_coconut_where_items_0), len([item for item in _coconut_where_items_0 if (isinstance)(item.itemResult, Failure)]))  #857 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summary)  #855 (line in Coconut source)


@_coconut_tco  #862 (line in Coconut source)
def evalSpec(spec: Spec) -> IO[Forest]:  #862 (line in Coconut source)
    """
    evalSpec :: Config -> SpecWith a -> IO (Config, [SpecTree a])
    -- (without the config, which a Spec can't change here)
    """  #866 (line in Coconut source)
    if TYPE_CHECKING:  #867 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(forest) for [_coconut_wildcard, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #867 (line in Coconut source)
    else:  #867 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #867 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #867 (line in Coconut source)
            if TYPE_CHECKING:  #867 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #867 (line in Coconut source)
                forest = _coconut_sentinel  #867 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #867 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #867 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #867 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, forest))', _coconut_match_args, _coconut_match_kwargs)  #867 (line in Coconut source)
            _coconut_match_temp_59 = _coconut_match_args[0]  #867 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2)):  #867 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, forest))', _coconut_match_args, _coconut_match_kwargs)  #867 (line in Coconut source)
            _coconut_match_set_name_forest = _coconut_match_temp_59[1]  #867 (line in Coconut source)
            if _coconut_match_kwargs:  #867 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, forest))', _coconut_match_args, _coconut_match_kwargs)  #867 (line in Coconut source)
            forest = _coconut_match_set_name_forest  #867 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #867 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #867 (line in Coconut source)
            return forest  #867 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(forest) for [_coconut_wildcard, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), spec.runSpecM)  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalSpec)  #862 (line in Coconut source)


@_coconut_tco  #870 (line in Coconut source)
def runSpec(spec: Spec, config: Config=defaultConfig) -> IO[Summary]:  #870 (line in Coconut source)
    """
    runSpec :: Spec -> Config -> IO Summary
    -- without reading any options
    """  #874 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_summary, (bind)(evalSpec(spec), (lambda forest: runSpecForest(forest, config))))  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSpec)  #870 (line in Coconut source)


@do  #878 (line in Coconut source)
async def hspecWithResult(defaults: Config, spec: Spec) -> IO[Summary]:  #879 (line in Coconut source)
    """
    hspecWithResult :: Config -> Spec -> IO Summary
    """  #882 (line in Coconut source)
    args = await getArgs  #883 (line in Coconut source)
    config = await readConfig(defaults, args)  #884 (line in Coconut source)
    report = nothing if not config.configRerun else await IO(  #885 (line in Coconut source)
        lambda: next((_read_report(path) for path in config.configFailureReport), nothing))  #886 (line in Coconut source)
    forest = await evalSpec(spec)  #888 (line in Coconut source)
    results = await withArgs([], runSpecForest(forest, _apply_report(report, config)))  #889 (line in Coconut source)
    summary = _summary(results)  #890 (line in Coconut source)
    had_failed = any((r.paths for r in report))  #891 (line in Coconut source)
    return hspecWithResult(defaults, spec) if config.configRerunAllOnSuccess and had_failed and isSuccess(summary) else (  #892 (line in Coconut source)
        pure(summary))  #893 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecWithResult)  #878 (line in Coconut source)


@_coconut_tco  #897 (line in Coconut source)
def hspecResult(spec: Spec) -> IO[Summary]:  #897 (line in Coconut source)
    """
    hspecResult :: Spec -> IO Summary
    """  #900 (line in Coconut source)
    return _coconut_tail_call_of(hspecWithResult)(defaultConfig, spec)  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecResult)  #897 (line in Coconut source)


@_coconut_tco  #904 (line in Coconut source)
def hspecWith(config: Config, spec: Spec) -> IO[Unit]:  #904 (line in Coconut source)
    """
    hspecWith :: Config -> Spec -> IO ()
    """  #907 (line in Coconut source)
    return _coconut_tail_call_of((bind))(hspecWithResult(config, spec), evaluateSummary)  #908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecWith)  #904 (line in Coconut source)


@_coconut_tco  #911 (line in Coconut source)
def hspec(spec: Spec) -> IO[Unit]:  #911 (line in Coconut source)
    """
    hspec :: Spec -> IO ()
    -- runs a spec, shows the results, and exits with status 1 if anything failed
    """  #915 (line in Coconut source)
    return _coconut_tail_call_of(hspecWith)(defaultConfig, spec)  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspec)  #911 (line in Coconut source)


__all__ = [  #919 (line in Coconut source)
    "readConfig",  #920 (line in Coconut source)
    "runSpecForest",  #921 (line in Coconut source)
    "hspecWithResult",  #922 (line in Coconut source)
    "hspec",  #923 (line in Coconut source)
    "runSpec",  #924 (line in Coconut source)
    "Summary",  #925 (line in Coconut source)
    "isSuccess",  #926 (line in Coconut source)
    "evaluateSummary",  #927 (line in Coconut source)
    "Config",  #928 (line in Coconut source)
    "defaultConfig",  #929 (line in Coconut source)
    "configAddFilter",  #930 (line in Coconut source)
    "filterPredicate",  #931 (line in Coconut source)
    "evalSpec",  #932 (line in Coconut source)
    "hspecResult",  #933 (line in Coconut source)
    "hspecWith"]  #934 (line in Coconut source)
