#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d5fad53

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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
from prelude.base.windows import write_report  #24 (line in Coconut source)
from prelude.base.io import IO  #25 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Either  #26 (line in Coconut source)
from prelude.base.types import Left  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)
from prelude.base.types import Unit  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #27 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #27 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancelMany  #27 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #27 (line in Coconut source)
from prelude.Control.Concurrent.QSem import QSem  #28 (line in Coconut source)
from prelude.Control.Concurrent.QSem import newQSem  #28 (line in Coconut source)
from prelude.Control.Concurrent.QSem import waitQSem  #28 (line in Coconut source)
from prelude.Control.Concurrent.QSem import signalQSem  #28 (line in Coconut source)
from prelude.Control.Exception import bracket_  #29 (line in Coconut source)
from prelude.Control.Exception import finally_  #29 (line in Coconut source)
from prelude.Control.Monad import foldM  #30 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  #31 (line in Coconut source)
from prelude.Data.IORef import newIORef  #32 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #32 (line in Coconut source)
from prelude.Data.IORef import readIORef  #32 (line in Coconut source)
from prelude.System.Console.GetOpt import Option  #33 (line in Coconut source)
from prelude.System.Console.GetOpt import NoArg  #33 (line in Coconut source)
from prelude.System.Console.GetOpt import ReqArg  #33 (line in Coconut source)
from prelude.System.Console.GetOpt import Permute  #33 (line in Coconut source)
from prelude.System.Console.GetOpt import getOpt  #33 (line in Coconut source)
from prelude.System.Console.GetOpt import usageInfo  #33 (line in Coconut source)
from prelude.System.Environment import getArgs  #41 (line in Coconut source)
from prelude.System.Environment import getEnvironment  #41 (line in Coconut source)
from prelude.System.Environment import getProgName  #41 (line in Coconut source)
from prelude.System.Environment import withArgs  #41 (line in Coconut source)
from prelude.System.Exit import exitFailure  #42 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #42 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #43 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import Path  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import Formatter  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import FormatConfig  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import checks  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import specdoc  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import progress  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import failed_examples  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import silent  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import formatRequirement  #44 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import joinPath  #44 (line in Coconut source)
import prelude.Test.Hspec.Core.Formatters as _F  #56 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Spec  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Tree  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Forest  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Node  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import NodeWithCleanup  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Leaf  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Item  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Params  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Result  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import ResultStatus  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Reason  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Error  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Success  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Pending  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Failure  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import safeEvaluate  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _filter_forest  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _focus_forest  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _items  #57 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _map_items  #57 (line in Coconut source)


class Summary(_coconut.NamedTuple("Summary", [("summaryExamples", 'int'), ("summaryFailures", 'int')])):  #76 (line in Coconut source)
    """
    data Summary = Summary {summaryExamples :: Int, summaryFailures :: Int}
    -- a Monoid
    """  #80 (line in Coconut source)

    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('summaryExamples', 'summaryFailures')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        summaryExamples: int  #76 (line in Coconut source)
        summaryFailures: int  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (summaryExamples, summaryFailures,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

    def __mappend__(self, other: Summary) -> Summary:  #82 (line in Coconut source)
        return Summary(  #83 (line in Coconut source)
            self.summaryExamples + other.summaryExamples,  #84 (line in Coconut source)
            self.summaryFailures + other.summaryFailures)  #85 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    def __mempty__() -> Summary:  #89 (line in Coconut source)
        return Summary(0, 0)  #89 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('summaryExamples', 'summaryFailures'))  #89 (line in Coconut source)

def isSuccess(summary: Summary) -> bool:  #92 (line in Coconut source)
    """
    isSuccess :: Summary -> Bool
    """  #95 (line in Coconut source)
    return summary.summaryFailures == 0  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def evaluateSummary(summary: Summary) -> IO[Unit]:  #99 (line in Coconut source)
    """
    evaluateSummary :: Summary -> IO ()
    -- exits with status 1 if anything failed
    """  #103 (line in Coconut source)
    if isSuccess(summary):  #104 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #104 (line in Coconut source)
    return exitFailure  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluateSummary)  #99 (line in Coconut source)


class Config(_coconut.NamedTuple("Config", [("configIgnoreConfigFile", 'bool'), ("configDryRun", 'bool'), ("configFocusedOnly", 'bool'), ("configFailOnEmpty", 'bool'), ("configFailOnFocused", 'bool'), ("configFailOnPending", 'bool'), ("configFailOnEmptyDescription", 'bool'), ("configFailFast", 'bool'), ("configRandomize", 'bool'), ("configSeed", 'Maybe[int]'), ("configFailureReport", 'Maybe[str]'), ("configRerun", 'bool'), ("configRerunAllOnSuccess", 'bool'), ("configFilterPredicate", 'Maybe[_coconut.typing.Callable[[Path], bool]]'), ("configSkipPredicate", 'Maybe[_coconut.typing.Callable[[Path], bool]]'), ("configQuickCheckMaxSuccess", 'Maybe[int]'), ("configQuickCheckMaxDiscardRatio", 'Maybe[int]'), ("configQuickCheckMaxSize", 'Maybe[int]'), ("configQuickCheckMaxShrinks", 'Maybe[int]'), ("configColorMode", 'Maybe[bool]'), ("configUnicodeMode", 'Maybe[bool]'), ("configDiff", 'bool'), ("configDiffContext", 'Maybe[int]'), ("configTimes", 'bool'), ("configPrintCpuTime", 'bool'), ("configExpertMode", 'bool'), ("configFormatter", 'Maybe[Formatter]'), ("configConcurrentJobs", 'Maybe[int]')])):  #107 (line in Coconut source)
    """
    data Config = Config {configDryRun :: Bool, configFailFast :: Bool, configFilterPredicate :: Maybe (Path -> Bool), ...}
    -- change defaultConfig with _replace. configColorMode and
    --  configUnicodeMode are Nothing() to find out what's supported
    """  #141 (line in Coconut source)


    #: defaultConfig :: Config
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('configIgnoreConfigFile', 'configDryRun', 'configFocusedOnly', 'configFailOnEmpty', 'configFailOnFocused', 'configFailOnPending', 'configFailOnEmptyDescription', 'configFailFast', 'configRandomize', 'configSeed', 'configFailureReport', 'configRerun', 'configRerunAllOnSuccess', 'configFilterPredicate', 'configSkipPredicate', 'configQuickCheckMaxSuccess', 'configQuickCheckMaxDiscardRatio', 'configQuickCheckMaxSize', 'configQuickCheckMaxShrinks', 'configColorMode', 'configUnicodeMode', 'configDiff', 'configDiffContext', 'configTimes', 'configPrintCpuTime', 'configExpertMode', 'configFormatter', 'configConcurrentJobs')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        configIgnoreConfigFile: bool  #107 (line in Coconut source)
        configDryRun: bool  #107 (line in Coconut source)
        configFocusedOnly: bool  #107 (line in Coconut source)
        configFailOnEmpty: bool  #107 (line in Coconut source)
        configFailOnFocused: bool  #107 (line in Coconut source)
        configFailOnPending: bool  #107 (line in Coconut source)
        configFailOnEmptyDescription: bool  #107 (line in Coconut source)
        configFailFast: bool  #107 (line in Coconut source)
        configRandomize: bool  #107 (line in Coconut source)
        configSeed: Maybe[int]  #107 (line in Coconut source)
        configFailureReport: Maybe[str]  #107 (line in Coconut source)
        configRerun: bool  #107 (line in Coconut source)
        configRerunAllOnSuccess: bool  #107 (line in Coconut source)
        configFilterPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]  #107 (line in Coconut source)
        configSkipPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]  #107 (line in Coconut source)
        configQuickCheckMaxSuccess: Maybe[int]  #107 (line in Coconut source)
        configQuickCheckMaxDiscardRatio: Maybe[int]  #107 (line in Coconut source)
        configQuickCheckMaxSize: Maybe[int]  #107 (line in Coconut source)
        configQuickCheckMaxShrinks: Maybe[int]  #107 (line in Coconut source)
        configColorMode: Maybe[bool]  #107 (line in Coconut source)
        configUnicodeMode: Maybe[bool]  #107 (line in Coconut source)
        configDiff: bool  #107 (line in Coconut source)
        configDiffContext: Maybe[int]  #107 (line in Coconut source)
        configTimes: bool  #107 (line in Coconut source)
        configPrintCpuTime: bool  #107 (line in Coconut source)
        configExpertMode: bool  #107 (line in Coconut source)
        configFormatter: Maybe[Formatter]  #107 (line in Coconut source)
        configConcurrentJobs: Maybe[int]  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (configIgnoreConfigFile, configDryRun, configFocusedOnly, configFailOnEmpty, configFailOnFocused, configFailOnPending, configFailOnEmptyDescription, configFailFast, configRandomize, configSeed, configFailureReport, configRerun, configRerunAllOnSuccess, configFilterPredicate, configSkipPredicate, configQuickCheckMaxSuccess, configQuickCheckMaxDiscardRatio, configQuickCheckMaxSize, configQuickCheckMaxShrinks, configColorMode, configUnicodeMode, configDiff, configDiffContext, configTimes, configPrintCpuTime, configExpertMode, configFormatter, configConcurrentJobs,) = _coconut.data_field_getters(28)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    def __new__(cls,  #107 (line in Coconut source)
        configIgnoreConfigFile: bool=False,  #108 (line in Coconut source)
        configDryRun: bool=False,  #109 (line in Coconut source)
        configFocusedOnly: bool=False,  #110 (line in Coconut source)
        configFailOnEmpty: bool=False,  #111 (line in Coconut source)
        configFailOnFocused: bool=False,  #112 (line in Coconut source)
        configFailOnPending: bool=False,  #113 (line in Coconut source)
        configFailOnEmptyDescription: bool=False,  #114 (line in Coconut source)
        configFailFast: bool=False,  #115 (line in Coconut source)
        configRandomize: bool=False,  #116 (line in Coconut source)
        configSeed: Maybe[int]=nothing,  #117 (line in Coconut source)
        configFailureReport: Maybe[str]=nothing,  #118 (line in Coconut source)
        configRerun: bool=False,  #119 (line in Coconut source)
        configRerunAllOnSuccess: bool=False,  #120 (line in Coconut source)
        configFilterPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]=nothing,  #121 (line in Coconut source)
        configSkipPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]=nothing,  #122 (line in Coconut source)
        configQuickCheckMaxSuccess: Maybe[int]=nothing,  #123 (line in Coconut source)
        configQuickCheckMaxDiscardRatio: Maybe[int]=nothing,  #124 (line in Coconut source)
        configQuickCheckMaxSize: Maybe[int]=nothing,  #125 (line in Coconut source)
        configQuickCheckMaxShrinks: Maybe[int]=nothing,  #126 (line in Coconut source)
        configColorMode: Maybe[bool]=nothing,  #127 (line in Coconut source)
        configUnicodeMode: Maybe[bool]=nothing,  #128 (line in Coconut source)
        configDiff: bool=True,  #129 (line in Coconut source)
        configDiffContext: Maybe[int]=Just(3),  #130 (line in Coconut source)
        configTimes: bool=False,  #131 (line in Coconut source)
        configPrintCpuTime: bool=False,  #132 (line in Coconut source)
        configExpertMode: bool=False,  #133 (line in Coconut source)
        configFormatter: Maybe[Formatter]=nothing,  #134 (line in Coconut source)
        configConcurrentJobs: Maybe[int]=nothing):  #135 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (configIgnoreConfigFile, configDryRun, configFocusedOnly, configFailOnEmpty, configFailOnFocused, configFailOnPending, configFailOnEmptyDescription, configFailFast, configRandomize, configSeed, configFailureReport, configRerun, configRerunAllOnSuccess, configFilterPredicate, configSkipPredicate, configQuickCheckMaxSuccess, configQuickCheckMaxDiscardRatio, configQuickCheckMaxSize, configQuickCheckMaxShrinks, configColorMode, configUnicodeMode, configDiff, configDiffContext, configTimes, configPrintCpuTime, configExpertMode, configFormatter, configConcurrentJobs))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17], 18: __new__.__defaults__[18], 19: __new__.__defaults__[19], 20: __new__.__defaults__[20], 21: __new__.__defaults__[21], 22: __new__.__defaults__[22], 23: __new__.__defaults__[23], 24: __new__.__defaults__[24], 25: __new__.__defaults__[25], 26: __new__.__defaults__[26], 27: __new__.__defaults__[27]}  #107 (line in Coconut source)
        _field_defaults = {"configIgnoreConfigFile": __new__.__defaults__[0], "configDryRun": __new__.__defaults__[1], "configFocusedOnly": __new__.__defaults__[2], "configFailOnEmpty": __new__.__defaults__[3], "configFailOnFocused": __new__.__defaults__[4], "configFailOnPending": __new__.__defaults__[5], "configFailOnEmptyDescription": __new__.__defaults__[6], "configFailFast": __new__.__defaults__[7], "configRandomize": __new__.__defaults__[8], "configSeed": __new__.__defaults__[9], "configFailureReport": __new__.__defaults__[10], "configRerun": __new__.__defaults__[11], "configRerunAllOnSuccess": __new__.__defaults__[12], "configFilterPredicate": __new__.__defaults__[13], "configSkipPredicate": __new__.__defaults__[14], "configQuickCheckMaxSuccess": __new__.__defaults__[15], "configQuickCheckMaxDiscardRatio": __new__.__defaults__[16], "configQuickCheckMaxSize": __new__.__defaults__[17], "configQuickCheckMaxShrinks": __new__.__defaults__[18], "configColorMode": __new__.__defaults__[19], "configUnicodeMode": __new__.__defaults__[20], "configDiff": __new__.__defaults__[21], "configDiffContext": __new__.__defaults__[22], "configTimes": __new__.__defaults__[23], "configPrintCpuTime": __new__.__defaults__[24], "configExpertMode": __new__.__defaults__[25], "configFormatter": __new__.__defaults__[26], "configConcurrentJobs": __new__.__defaults__[27]}  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('configIgnoreConfigFile', 'configDryRun', 'configFocusedOnly', 'configFailOnEmpty', 'configFailOnFocused', 'configFailOnPending', 'configFailOnEmptyDescription', 'configFailFast', 'configRandomize', 'configSeed', 'configFailureReport', 'configRerun', 'configRerunAllOnSuccess', 'configFilterPredicate', 'configSkipPredicate', 'configQuickCheckMaxSuccess', 'configQuickCheckMaxDiscardRatio', 'configQuickCheckMaxSize', 'configQuickCheckMaxShrinks', 'configColorMode', 'configUnicodeMode', 'configDiff', 'configDiffContext', 'configTimes', 'configPrintCpuTime', 'configExpertMode', 'configFormatter', 'configConcurrentJobs'))  #107 (line in Coconut source)

defaultConfig = Config()  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def configAddFilter(pred: _coconut.typing.Callable[[Path], bool], config: Config) -> Config:  #148 (line in Coconut source)
    """
    configAddFilter :: (Path -> Bool) -> Config -> Config
    -- also runs the examples that pred holds for (once there's a filter,
    --  only what one holds for runs)
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(configFilterPredicate=_either_of(config.configFilterPredicate, pred))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(configAddFilter)  #148 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def _either_of(old: Maybe[_coconut.typing.Callable[[Path], bool]], new: _coconut.typing.Callable[[Path], bool]) -> Maybe[_coconut.typing.Callable[[Path], bool]]:  #157 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        if _coconut.isinstance(old, Just):  #159 (line in Coconut source)
            _coconut_case_old_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #159 (line in Coconut source)
            return Just(lambda path: _coconut_case_old_0(path) or new(path))  #159 (line in Coconut source)
        return Just(new)  #160 (line in Coconut source)


else:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    @_coconut_match_params('1 old, new', {"old": 'Maybe[_coconut.typing.Callable[[Path], bool]]', "new": '_coconut.typing.Callable[[Path], bool]', "return": 'Maybe[_coconut.typing.Callable[[Path], bool]]'})  #157 (line in Coconut source)
    def _either_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
        if not _coconut_match_check_0:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #159 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_1  #159 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #159 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_2[0]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #159 (line in Coconut source)
                        _coconut_match_check_0 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                old = _coconut_match_set_name_old  #159 (line in Coconut source)
                new = _coconut_match_set_name_new  #159 (line in Coconut source)

                return _coconut_tail_call_of(Just)(lambda path: old(path) or new(path))  #159 (line in Coconut source)

        if not _coconut_match_check_0:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #160 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_3  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                new = _coconut_match_set_name_new  #160 (line in Coconut source)

                return _coconut_tail_call_of(Just)(new)  #160 (line in Coconut source)



        if not _coconut_match_check_0:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _either_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #157 (line in Coconut source)




def filterPredicate(pattern: str) -> (_coconut.typing.Callable[[Path], bool]):  #163 (line in Coconut source)
    """
    filterPredicate :: String -> Path -> Bool
    """  #166 (line in Coconut source)
    return lambda path: pattern in joinPath(path) or pattern in formatRequirement(path)  #167 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterPredicate)  #163 (line in Coconut source)


class _Option(_coconut.NamedTuple("_Option", [("short", 'str'), ("name", 'str'), ("parse", '_coconut.typing.Callable[[str], T.Any]'), ("change", '_coconut.typing.Callable[[Config, T.Any], Config]'), ("description", 'str'), ("arg", '_coconut.typing.Optional[str]')])):  #173 (line in Coconut source)
    """
    An option: parse gives what change puts into the config, or raises a
    ValueError. A flag has no arg, and parse and change get "yes" or "no".
    """  #184 (line in Coconut source)


    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('short', 'name', 'parse', 'change', 'description', 'arg')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        short: str  #173 (line in Coconut source)
        name: str  #173 (line in Coconut source)
        parse: _coconut.typing.Callable[[str], T.Any]  #173 (line in Coconut source)
        change: _coconut.typing.Callable[[Config, T.Any], Config]  #173 (line in Coconut source)
        description: str  #173 (line in Coconut source)
        arg: _coconut.typing.Optional[str]  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (short, name, parse, change, description, arg,) = _coconut.data_field_getters(6)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    def __new__(cls,  #173 (line in Coconut source)
        short: str,  #174 (line in Coconut source)
        name: str,  #175 (line in Coconut source)
        parse: _coconut.typing.Callable[[str], T.Any],  #176 (line in Coconut source)
        change: _coconut.typing.Callable[[Config, T.Any], Config],  #177 (line in Coconut source)
        description: str,  #178 (line in Coconut source)
        arg: _coconut.typing.Optional[str]=None):  #179 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (short, name, parse, change, description, arg))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0]}  #173 (line in Coconut source)
        _field_defaults = {"arg": __new__.__defaults__[0]}  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('short', 'name', 'parse', 'change', 'description', 'arg'))  #173 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def _yes_or_no(text: str) -> bool:  #187 (line in Coconut source)
    return _coconut_tail_call_of(_lookup)({"yes": True, "no": False}, text)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yes_or_no)  #187 (line in Coconut source)


def _flag(name: str, field: str, description: str, short: str="") -> _Option:  #190 (line in Coconut source)
    return _Option(  #191 (line in Coconut source)
        short,  #192 (line in Coconut source)
        name,  #193 (line in Coconut source)
        _yes_or_no,  #194 (line in Coconut source)
        lambda config, on: config._replace(**{field: on}),  #195 (line in Coconut source)
        description)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag)  #190 (line in Coconut source)


def _number(name: str, field: str, description: str, short: str="") -> _Option:  #200 (line in Coconut source)
    return _Option(  #201 (line in Coconut source)
        short,  #202 (line in Coconut source)
        name,  #203 (line in Coconut source)
        int,  #204 (line in Coconut source)
        lambda config, n: config._replace(**{field: Just(n)}),  #205 (line in Coconut source)
        description,  #206 (line in Coconut source)
        "N")  #207 (line in Coconut source)


#: the formatters that --format knows
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #200 (line in Coconut source)


_formatters = {  #212 (line in Coconut source)
    "checks": checks,  #213 (line in Coconut source)
    "specdoc": specdoc,  #214 (line in Coconut source)
    "progress": progress,  #215 (line in Coconut source)
    "failed-examples": failed_examples,  #216 (line in Coconut source)
    "silent": silent}  #217 (line in Coconut source)

_fail_on = {  #220 (line in Coconut source)
    "empty": "configFailOnEmpty",  #221 (line in Coconut source)
    "focused": "configFailOnFocused",  #222 (line in Coconut source)
    "pending": "configFailOnPending",  #223 (line in Coconut source)
    "empty-description": "configFailOnEmptyDescription"}  #224 (line in Coconut source)


def _parse_fail_on(text: str) -> T.List[str]:  #228 (line in Coconut source)
    return [_lookup(_fail_on, item) for item in text.split(",")]  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_fail_on)  #228 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #233 (line in Coconut source)

def _lookup(options: T.Mapping[str, _coconut_typevar_A_0], name: str) -> _coconut_typevar_A_0:  #233 (line in Coconut source)
    if name not in options:  #234 (line in Coconut source)
        raise ValueError(name)  #235 (line in Coconut source)
    return options[name]  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #233 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _set_all(fields: _coconut.typing.Iterable[str], on: bool, config: Config) -> Config:  #239 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(  #239 (line in Coconut source)
        **{field: on for field in fields})  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_all)  #239 (line in Coconut source)


_options = [  #244 (line in Coconut source)
    _Option(  #245 (line in Coconut source)
        "m", "match", filterPredicate, lambda config, pred: configAddFilter(pred, config),  #246 (line in Coconut source)
        "only run examples that match given PATTERN", "PATTERN"),  #247 (line in Coconut source)
    _Option(  #249 (line in Coconut source)
        "", "skip", filterPredicate, lambda config, pred: (  #250 (line in Coconut source)
            config._replace(  #251 (line in Coconut source)
                configSkipPredicate=_either_of(config.configSkipPredicate, pred)))  #252 (line in Coconut source)
        , "skip examples that match given PATTERN", "PATTERN"),  #254 (line in Coconut source)
    _flag(  #256 (line in Coconut source)
        "dry-run",  #257 (line in Coconut source)
        "configDryRun",  #258 (line in Coconut source)
        "pretend that everything passed; don't verify anything"),  #259 (line in Coconut source)
    _flag(  #261 (line in Coconut source)
        "focused-only",  #262 (line in Coconut source)
        "configFocusedOnly",  #263 (line in Coconut source)
        "do not run anything, unless there are focused spec items"),  #264 (line in Coconut source)
    _Option(  #266 (line in Coconut source)
        "",  #267 (line in Coconut source)
        "fail-on",  #268 (line in Coconut source)
        _parse_fail_on,  #269 (line in Coconut source)
        lambda config, fields: _set_all(fields, True, config),  #270 (line in Coconut source)
        "fail on given ITEMS, separated by commas: " + ", ".join(_fail_on), "ITEMS"),  #271 (line in Coconut source)
    _Option(  #273 (line in Coconut source)
        "",  #274 (line in Coconut source)
        "no-fail-on",  #275 (line in Coconut source)
        _parse_fail_on,  #276 (line in Coconut source)
        lambda config, fields: _set_all(fields, False, config),  #277 (line in Coconut source)
        "do not fail on given ITEMS", "ITEMS"),  #278 (line in Coconut source)
    _Option(  #280 (line in Coconut source)
        "", "strict", _yes_or_no,  #281 (line in Coconut source)
        lambda config, on: _set_all(  #282 (line in Coconut source)
            ["configFailOnFocused", "configFailOnPending"], on, config),  #283 (line in Coconut source)
        "same as --fail-on=focused,pending"),  #285 (line in Coconut source)
    _flag("fail-fast", "configFailFast", "abort on first failure"),  #287 (line in Coconut source)
    _flag("randomize", "configRandomize", "randomize execution order"),  #288 (line in Coconut source)
    _flag(  #289 (line in Coconut source)
        "rerun",  #290 (line in Coconut source)
        "configRerun",  #291 (line in Coconut source)
        "rerun all examples that failed in the previous test run (needs --failure-report)",  #292 (line in Coconut source)
        "r"),  #293 (line in Coconut source)
    _Option(  #295 (line in Coconut source)
        "",  #296 (line in Coconut source)
        "failure-report",  #297 (line in Coconut source)
        ident,  #298 (line in Coconut source)
        lambda config, path: config._replace(configFailureReport=Just(path)),  #299 (line in Coconut source)
        "read/write a failure report for use with --rerun", "FILE"),  #300 (line in Coconut source)
    _flag(  #302 (line in Coconut source)
        "rerun-all-on-success", "configRerunAllOnSuccess",  #303 (line in Coconut source)
        "run everything after a previously failing rerun succeeds for the first time"),  #304 (line in Coconut source)
    _number(  #306 (line in Coconut source)
        "jobs",  #307 (line in Coconut source)
        "configConcurrentJobs",  #308 (line in Coconut source)
        "run at most N parallelizable tests simultaneously",  #309 (line in Coconut source)
        "j"),  #310 (line in Coconut source)
    _number("seed", "configSeed", "used seed for --randomize and QuickCheck properties"),  #312 (line in Coconut source)
    _Option(  #313 (line in Coconut source)
        "f",  #314 (line in Coconut source)
        "format",  #315 (line in Coconut source)
        _coconut_partial(_lookup, _formatters),  #316 (line in Coconut source)
        lambda config, fmt: config._replace(configFormatter=Just(fmt)),  #317 (line in Coconut source)
        "use a custom formatter; this can be one of " + ", ".join(_formatters), "NAME"),  #318 (line in Coconut source)
    _Option(  #320 (line in Coconut source)
        "",  #321 (line in Coconut source)
        "color",  #322 (line in Coconut source)
        _yes_or_no,  #323 (line in Coconut source)
        lambda config, on: config._replace(configColorMode=Just(on)),  #324 (line in Coconut source)
        "colorize the output"),  #325 (line in Coconut source)
    _Option(  #327 (line in Coconut source)
        "",  #328 (line in Coconut source)
        "unicode",  #329 (line in Coconut source)
        _yes_or_no,  #330 (line in Coconut source)
        lambda config, on: config._replace(configUnicodeMode=Just(on)),  #331 (line in Coconut source)
        "output unicode"),  #332 (line in Coconut source)
    _flag("diff", "configDiff", "show colorized diffs"),  #334 (line in Coconut source)
    _Option(  #335 (line in Coconut source)
        "", "diff-context", lambda text: nothing if text == "full" else Just(int(text)),  #336 (line in Coconut source)
        lambda config, n: config._replace(configDiffContext=n),  #337 (line in Coconut source)
        "output N lines of diff context, or 'full'",  #338 (line in Coconut source)
        "N"),  #339 (line in Coconut source)
    _flag("times", "configTimes", "report times for individual spec items"),  #341 (line in Coconut source)
    _flag("print-cpu-time", "configPrintCpuTime", "include used CPU time in summary"),  #342 (line in Coconut source)
    _flag("expert", "configExpertMode", "be less verbose"),  #343 (line in Coconut source)
    _number(  #344 (line in Coconut source)
        "qc-max-success",  #345 (line in Coconut source)
        "configQuickCheckMaxSuccess",  #346 (line in Coconut source)
        "successful tests before a property succeeds",  #347 (line in Coconut source)
        "a"),  #348 (line in Coconut source)
    _number(  #350 (line in Coconut source)
        "qc-max-discard",  #351 (line in Coconut source)
        "configQuickCheckMaxDiscardRatio",  #352 (line in Coconut source)
        "discarded tests per successful one before giving up"),  #353 (line in Coconut source)
    _number(  #355 (line in Coconut source)
        "qc-max-size",  #356 (line in Coconut source)
        "configQuickCheckMaxSize",  #357 (line in Coconut source)
        "size to use for the biggest test cases"),  #358 (line in Coconut source)
    _number(  #360 (line in Coconut source)
        "qc-max-shrinks",  #361 (line in Coconut source)
        "configQuickCheckMaxShrinks",  #362 (line in Coconut source)
        "shrinks to perform before giving up"),  #363 (line in Coconut source)
    _flag(  #365 (line in Coconut source)
        "ignore-dot-hspec",  #366 (line in Coconut source)
        "configIgnoreConfigFile",  #367 (line in Coconut source)
        "do not read options from ~/.hspec and .hspec")]  #368 (line in Coconut source)


#: what --help parses as
_help = object()  #374 (line in Coconut source)


def _descriptions(opt: _Option) -> T.List[Option[T.Any]]:  #377 (line in Coconut source)
    """opt for getOpt, whose results are pairs of an _Option and its argument."""  #378 (line in Coconut source)
    return [Option(opt.short, [opt.name,], ReqArg(lambda text: (opt, text), opt.arg), opt.description),] if opt.arg is not None else [  #379 (line in Coconut source)
        Option(opt.short, [opt.name,], NoArg((opt, "yes")), opt.description),  #380 (line in Coconut source)
        Option("", ["no-" + opt.name,], NoArg((opt, "no")), "")]  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_descriptions)  #377 (line in Coconut source)


_help_option = Option("", ["help",], NoArg((_help, "")), "display this help and exit")  #385 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def _usage(name: str) -> str:  #388 (line in Coconut source)
    """What --help shows."""  #389 (line in Coconut source)
    return _coconut_tail_call_of(usageInfo)(f"Usage: {name} [OPTION]...\n\nOPTIONS", [_help_option,] + [  #390 (line in Coconut source)
        Option(  #391 (line in Coconut source)
            opt.short,  #392 (line in Coconut source)
            [opt.name,] if opt.arg is not None else ["[no-]" + opt.name,],  #393 (line in Coconut source)
            NoArg(None) if opt.arg is None else ReqArg(ident, opt.arg),  #394 (line in Coconut source)
            opt.description  #395 (line in Coconut source)
        ) for opt in _options])  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_usage)  #388 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def _set_option(name: str, config: Config, setting: T.Any) -> Either[str, Config]:  #400 (line in Coconut source)
    """config with an option and its argument, or an error; name is how the option was given."""  #401 (line in Coconut source)
    _coconut_where_opt_0, _coconut_where_text_0 = setting  #405 (line in Coconut source)
    _coconut_where_parsed_0 = safe_call(_coconut_where_opt_0.parse, _coconut_where_text_0)  #406 (line in Coconut source)


    if _coconut_where_parsed_0.error is None:  #402 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_coconut_where_opt_0.change(config, _coconut_where_parsed_0.result))  #402 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"invalid argument `{_coconut_where_text_0}' for `{name}'")  #403 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_option)  #400 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def _parse_options(args: _coconut.typing.Sequence[str], config: Config) -> Either[str, Config]:  #409 (line in Coconut source)
    """
    Reads the options in some arguments, giving an error message if there's
    something wrong with them.
    """  #413 (line in Coconut source)
    settings, others, errors = getOpt(  #414 (line in Coconut source)
        Permute(),  #415 (line in Coconut source)
        [_help_option,] + [d for opt in _options for d in _descriptions(opt)],  #416 (line in Coconut source)
        args)  #417 (line in Coconut source)
    problems = errors + [f"unexpected argument `{arg}'\n" for arg in others]  #419 (line in Coconut source)
    if problems:  #420 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problems[0].rstrip("\n"))  #420 (line in Coconut source)
    if all((opt is not _help for opt, _ in settings)):  #426 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(  #425 (line in Coconut source)
            foldM(  #421 (line in Coconut source)
                lambda config, setting: _set_option("--" + setting[0].name, config, setting),  #422 (line in Coconut source)
                config,  #423 (line in Coconut source)
                settings),  #424 (line in Coconut source)
            Left(""))  #425 (line in Coconut source)
    return _coconut_tail_call_of(Left)("")  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_options)  #409 (line in Coconut source)


@do  #430 (line in Coconut source)
@_coconut_lazy_annotated  #431 (line in Coconut source)
async def _or_exit(result: Either[str, Config]) -> IO[Config]:  #431 (line in Coconut source)
    """
    The config, or an error message and exit (or the usage, for --help, whose
    message is empty).
    """  #435 (line in Coconut source)
    name = await getProgName  #436 (line in Coconut source)
    _coconut_case_match_to_0 = result  #437 (line in Coconut source)
    if not TYPE_CHECKING:  #438 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_sentinel  #438 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #438 (line in Coconut source)
    if TYPE_CHECKING:  #438 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #438 (line in Coconut source)
        _coconut_match_set_name_config = _coconut.unmatched  #438 (line in Coconut source)
        config = _coconut.unmatched  #438 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #438 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #438 (line in Coconut source)
            _coconut_match_set_name_config = _coconut_match_temp_5[0]  #438 (line in Coconut source)
            _coconut_case_match_check_0 = True  #438 (line in Coconut source)
    if _coconut_case_match_check_0:  #438 (line in Coconut source)
        config = _coconut_match_set_name_config  #438 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #438 (line in Coconut source)
        return pure(config)  #439 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #440 (line in Coconut source)
        if not TYPE_CHECKING:  #440 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))  #440 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #440 (line in Coconut source)
            if TYPE_CHECKING:  #440 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #440 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #440 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #440 (line in Coconut source)
                if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_4[0] == ""):  #440 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #440 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #440 (line in Coconut source)
            return (seqM)(IO(lambda: _sys.stdout.write(_usage(name))), exitSuccess)  #441 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #442 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #442 (line in Coconut source)
            if TYPE_CHECKING:  #442 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #442 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut.unmatched  #442 (line in Coconut source)
                msg = _coconut.unmatched  #442 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #442 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #442 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #442 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_6[0]  #442 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #442 (line in Coconut source)
            if _coconut_case_match_check_0:  #442 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #442 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #442 (line in Coconut source)
            return (seqM)(IO(  #443 (line in Coconut source)
                lambda: _sys.stderr.write(  #444 (line in Coconut source)
                    f"{name}: {msg}\nTry `{name} --help' for more information.\n")),  #445 (line in Coconut source)
                exitFailure)  #447 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #437 (line in Coconut source)
        if TYPE_CHECKING:  #437 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #437 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #437 (line in Coconut source)
                _coconut.match_already_handled()  #437 (line in Coconut source)
            else:  #437 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #437 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #437 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #437 (line in Coconut source)


def _read_options_file(path: str) -> T.List[str]:  #450 (line in Coconut source)
    """The options in a config file, if there is one."""  #451 (line in Coconut source)
    if not _os.path.isfile(path):  #452 (line in Coconut source)
        return []  #453 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #454 (line in Coconut source)
        return _shlex.split(file.read(), comments=True)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_options_file)  #450 (line in Coconut source)


def _environment_options(env: T.Mapping[str, str]) -> T.List[(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[_Option, str])])]:  #458 (line in Coconut source)
    return [  #459 (line in Coconut source)
        (name, (opt, env[name]))  #460 (line in Coconut source)
        for opt in _options  #461 (line in Coconut source)
        for name in ["HSPEC_" + opt.name.upper().replace("-", "_"),]  #462 (line in Coconut source)
        if name in env]  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_environment_options)  #458 (line in Coconut source)


@do  #467 (line in Coconut source)
@_coconut_lazy_annotated  #468 (line in Coconut source)
async def readConfig(config: Config, args: _coconut.typing.Sequence[str]) -> IO[Config]:  #468 (line in Coconut source)
    """
    readConfig :: Config -> [String] -> IO Config
    -- adds the options from the config files, the environment, and args
    """  #472 (line in Coconut source)
    env = dict(await getEnvironment)  #473 (line in Coconut source)
    given = await _or_exit(_parse_options(args, config))  #474 (line in Coconut source)
    files = [] if given.configIgnoreConfigFile or env.get("HSPEC_IGNORE_DOT_HSPEC") == "yes" else await IO(  #475 (line in Coconut source)
        lambda: _read_options_file(_os.path.expanduser("~/.hspec")) + _read_options_file(  #476 (line in Coconut source)
            ".hspec"))  #477 (line in Coconut source)
    from_files = await _or_exit(  #480 (line in Coconut source)
        _parse_options(files + _shlex.split(env.get("HSPEC_OPTIONS", "")), config))  #481 (line in Coconut source)
    if TYPE_CHECKING:  #483 (line in Coconut source)
        _coconut_lambda_0 = (lambda config, _coconut_lambda_arg_1: ([(_set_option(name, config, setting)) for [name, setting] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #484 (line in Coconut source)
    else:  #483 (line in Coconut source)
        @_coconut_tco  #483 (line in Coconut source)
        @_coconut_match_params('2 config, _coconut_match_arg_1')  #483 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #483 (line in Coconut source)
            if TYPE_CHECKING:  #483 (line in Coconut source)
                _coconut_match_set_name_config = _coconut.unmatched  #483 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #483 (line in Coconut source)
                _coconut_match_set_name_setting = _coconut.unmatched  #483 (line in Coconut source)
                config = _coconut.unmatched  #484 (line in Coconut source)
                name = _coconut.unmatched  #484 (line in Coconut source)
                setting = _coconut.unmatched  #484 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #483 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #483 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("config" not in _coconut_match_kwargs)):  #483 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (config, (name, setting))', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)
            _coconut_match_set_name_config = _coconut_match_args[0]  #483 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[1]  #483 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #483 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (config, (name, setting))', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_7[0]  #483 (line in Coconut source)
            _coconut_match_set_name_setting = _coconut_match_temp_7[1]  #483 (line in Coconut source)
            if _coconut_match_kwargs:  #483 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (config, (name, setting))', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)
            config = _coconut_match_set_name_config  #483 (line in Coconut source)
            name = _coconut_match_set_name_name  #483 (line in Coconut source)
            setting = _coconut_match_set_name_setting  #483 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #483 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (config, (name, setting))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #483 (line in Coconut source)
            return _coconut_tail_call_of(_set_option)(name, config, setting)  #484 (line in Coconut source)

    from_env = await _or_exit(  #483 (line in Coconut source)
        (asTypeOf)  #487 (line in Coconut source)
        (foldM(  #483 (line in Coconut source)
        (((lambda config, _coconut_lambda_arg_1: ([(_set_option(name, config, setting)) for [name, setting] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #484 (line in Coconut source)
        from_files,  #485 (line in Coconut source)
        _environment_options(env)),  #486 (line in Coconut source)
        Left("")))  #487 (line in Coconut source)
    return _or_exit(_parse_options(args, from_env))  #488 (line in Coconut source)


# Failure reports:



class _Report(_coconut.NamedTuple("_Report", [("seed", 'int'), ("paths", 'T.List[Path]')])):  #494 (line in Coconut source)
    __slots__ = ()  #494 (line in Coconut source)
    _coconut_is_data = True  #494 (line in Coconut source)
    __match_args__ = ('seed', 'paths')  #494 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #494 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #494 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #494 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #494 (line in Coconut source)
    def __eq__(self, other):  #494 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #494 (line in Coconut source)
    def __hash__(self):  #494 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #494 (line in Coconut source)
    if not TYPE_CHECKING:  #494 (line in Coconut source)
        seed: int  #494 (line in Coconut source)
        paths: T.List[Path]  #494 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #494 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #494 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #494 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #494 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #494 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, paths,) = _coconut.data_field_getters(2)  #494 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #494 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed', 'paths'))  #494 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def _read_report(path: str) -> Maybe[_Report]:  #497 (line in Coconut source)
    if not _os.path.isfile(path):  #498 (line in Coconut source)
        return nothing  #499 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #500 (line in Coconut source)
        report = _json.load(file)  #501 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #502 (line in Coconut source)
        _Report(  #503 (line in Coconut source)
            report["seed"], [(tuple(groups), name) for groups, name in report["paths"]]))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_report)  #497 (line in Coconut source)


def _write_report(path: str, report: _Report) -> Unit:  #509 (line in Coconut source)
    with open(path, "w", encoding="utf-8") as file:  #510 (line in Coconut source)
        _json.dump({"seed": report.seed, "paths": report.paths}, file)  #511 (line in Coconut source)
    return ()  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_report)  #509 (line in Coconut source)


if TYPE_CHECKING:  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    def _apply_report(report: Maybe[_Report], config: Config) -> Config:  #515 (line in Coconut source)
        """Only runs what failed the last time, with the same seed."""  #515 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
        if _coconut.isinstance(report, Just) and _coconut.bool():  #518 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(report))[0]  #518 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Report)  #518 (line in Coconut source)
            seed = _coconut_case_item_0.seed  #518 (line in Coconut source)
            paths = _coconut_case_item_0.paths  #518 (line in Coconut source)
            return config._replace(  #518 (line in Coconut source)
                configSeed=(alt)(config.configSeed, Just(seed)),  #519 (line in Coconut source)
                configFilterPredicate=(alt)(config.configFilterPredicate, (  #520 (line in Coconut source)
                    Just(lambda path: path in paths) if paths else nothing)))  #521 (line in Coconut source)
        return config  #524 (line in Coconut source)


# Running:


else:  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    @_coconut_match_params('1 report, config', {"report": 'Maybe[_Report]', "config": 'Config', "return": 'Config'})  #515 (line in Coconut source)
    def _apply_report(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #515 (line in Coconut source)
        """Only runs what failed the last time, with the same seed."""  #515 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #515 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #515 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #515 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #515 (line in Coconut source)
        if not _coconut_match_check_1:  #518 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #518 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)):  #518 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #518 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #518 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or  #518 (line in Coconut source)
                    _coconut_type(Just) is _coconut_type else  #519 (line in Coconut source)
                        _coconut_checkable(Just)):  #521 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_temp_9  #518 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #518 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #518 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, _Report):  #518 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Report and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, _Report, '_Report', 2)  #518 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #518 (line in Coconut source)
                                _coconut_match_set_name_seed = _coconut_match_temp_12[0]  #518 (line in Coconut source)
                                _coconut_match_set_name_paths = _coconut_match_temp_12[1]  #518 (line in Coconut source)
                                if not _coconut_match_kwargs:  #518 (line in Coconut source)
                                    _coconut_match_check_1 = True  #518 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #518 (line in Coconut source)
                        _coconut_match_check_1 = None  #518 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #518 (line in Coconut source)
            if _coconut_match_check_1:  #518 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #518 (line in Coconut source)
                paths = _coconut_match_set_name_paths  #518 (line in Coconut source)
                config = _coconut_match_set_name_config  #518 (line in Coconut source)

                return _coconut_tail_call_of(config._replace)(  #518 (line in Coconut source)
                    configSeed=(alt)(config.configSeed, Just(seed)),  #519 (line in Coconut source)
                    configFilterPredicate=(alt)(config.configFilterPredicate, (  #520 (line in Coconut source)
                        Just(lambda path: path in paths) if paths else nothing)))  #521 (line in Coconut source)

        if not _coconut_match_check_1:  #524 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #524 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)):  #524 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #524 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_temp_13  #524 (line in Coconut source)
                if not _coconut_match_kwargs:  #524 (line in Coconut source)
                    _coconut_match_check_1 = True  #524 (line in Coconut source)
            if _coconut_match_check_1:  #524 (line in Coconut source)
                config = _coconut_match_set_name_config  #524 (line in Coconut source)

                return config  #524 (line in Coconut source)






        if not _coconut_match_check_1:  #515 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply_report', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #515 (line in Coconut source)




class _coconut_union__Step(_coconut.union_base):  #530 (line in Coconut source)
    """
    What happens while a spec runs, in order. An example's cleanups are those
    of the groups it's in, innermost first, each with whether it's the last
    example in there.
    """  #535 (line in Coconut source)
    __slots__ = ()  #530 (line in Coconut source)
    if TYPE_CHECKING:  #530 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_GroupStarted], _coconut.typing.Type[_GroupDone], _coconut.typing.Type[_Example]], ...]]'  #530 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Step]]'  #530 (line in Coconut source)
    else:  #530 (line in Coconut source)
        _coconut_union_variants = ('_GroupStarted', '_GroupDone', '_Example')  #530 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Step = _coconut.class_named(_coconut_py_str('_Step'))(_coconut_union__Step)  #530 (line in Coconut source)
class _GroupStarted(_coconut_union__Step, _coconut.NamedTuple("_GroupStarted", [("path", 'Path')]), _coconut.union_variant):  #536 (line in Coconut source)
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
class _GroupDone(_coconut_union__Step, _coconut.NamedTuple("_GroupDone", [("path", 'Path')]), _coconut.union_variant):  #537 (line in Coconut source)
    __slots__ = ()  #537 (line in Coconut source)
    _coconut_is_data = True  #537 (line in Coconut source)
    __match_args__ = ('path',)  #537 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #537 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #537 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #537 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #537 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #537 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #537 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #537 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #537 (line in Coconut source)
class _Example(_coconut_union__Step, _coconut.NamedTuple("_Example", [("path", 'Path'), ("item", 'Item'), ("cleanups", 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]')]), _coconut.union_variant):  #538 (line in Coconut source)
    __slots__ = ()  #538 (line in Coconut source)
    _coconut_is_data = True  #538 (line in Coconut source)
    __match_args__ = ('path', 'item', 'cleanups')  #538 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #538 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #538 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #538 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #538 (line in Coconut source)
    def __eq__(self, other):  #538 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #538 (line in Coconut source)
    def __hash__(self):  #538 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #538 (line in Coconut source)
    if not TYPE_CHECKING:  #538 (line in Coconut source)
        path: Path  #538 (line in Coconut source)
        item: Item  #538 (line in Coconut source)
        cleanups: T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]  #538 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #538 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #538 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #538 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #538 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #538 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, item, cleanups,) = _coconut.data_field_getters(3)  #538 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #538 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'item', 'cleanups'))  #538 (line in Coconut source)


if TYPE_CHECKING:  #530 (line in Coconut source)
    _Step: _coconut.typing.TypeAlias = _GroupStarted | _GroupDone | _Example  #530 (line in Coconut source)
else:  #530 (line in Coconut source)
    _coconut_union__Step.__union_variants__ = (_GroupStarted, _GroupDone, _Example)  #530 (line in Coconut source)
    _coconut_union__Step.__union__ = _coconut_union__Step  #530 (line in Coconut source)
    _Step = _coconut_union__Step  #530 (line in Coconut source)

if TYPE_CHECKING:  #541 (line in Coconut source)
    _Cleanups = _coconut.TypeAliasType("_Cleanups", 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]')  # type: _coconut.typing.TypeAlias  #541 (line in Coconut source)
else:  #541 (line in Coconut source)
    _Cleanups = _coconut_type_alias('_Cleanups', 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]', _coconut.globals())  #541 (line in Coconut source)



if TYPE_CHECKING:  #544 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    def _steps(groups: T.Tuple[str, ...], cleanups: _Cleanups, tree: Tree) -> T.List[_Step]:  #544 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #544 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(Node, 2)[0] or Node) or _coconut.isinstance(tree, _coconut.unhandled_data_type(NodeWithCleanup, 2)[0] or NodeWithCleanup) or _coconut.isinstance(tree, _coconut.unhandled_data_type(Leaf, 1)[0] or Leaf):  #544 (line in Coconut source)
                pass  #544 (line in Coconut source)
            else:  #544 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #544 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #546 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #551 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #553 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #546 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[0]  #546 (line in Coconut source)
            _coconut_case_children_0 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[1]  #546 (line in Coconut source)
            return ([_GroupStarted((groups, name)),]  #547 (line in Coconut source)
                + _forest_steps(groups + (name,), cleanups, _coconut_case_children_0)  #548 (line in Coconut source)
                + [_GroupDone((groups, name)),])  #549 (line in Coconut source)
        if _coconut.isinstance(tree, NodeWithCleanup):  #551 (line in Coconut source)
            cleanup = _coconut.data_fields_tuple(_coconut.fields_of(NodeWithCleanup)(tree))[0]  #551 (line in Coconut source)
            _coconut_case_children_1 = _coconut.data_fields_tuple(_coconut.fields_of(NodeWithCleanup)(tree))[1]  #551 (line in Coconut source)
            return _forest_steps(groups, ((cleanup, True),) + cleanups, _coconut_case_children_1)  #552 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #553 (line in Coconut source)
            item = _coconut.data_fields_tuple(_coconut.fields_of(Leaf)(tree))[0]  #553 (line in Coconut source)
            return [_Example((groups, item.itemRequirement), item, cleanups),]  #554 (line in Coconut source)


        raise _coconut.NotImplementedError  #544 (line in Coconut source)
else:  #544 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    @_coconut_match_params('3 groups, cleanups, tree', {"groups": 'T.Tuple[str, ...]', "cleanups": '_Cleanups', "tree": 'Tree', "return": 'T.List[_Step]'})  #544 (line in Coconut source)
    def _steps(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #544 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #544 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #544 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #544 (line in Coconut source)
        if not _coconut_match_check_2:  #546 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #546 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #546 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #546 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #546 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node)):  #546 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Node, 'Node', 2)  # type: _coconut_matched_fields  #546 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #546 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #546 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_15[1]  #546 (line in Coconut source)
                        if not _coconut_match_kwargs:  #546 (line in Coconut source)
                            _coconut_match_check_2 = True  #546 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #546 (line in Coconut source)
                        _coconut_match_check_2 = None  #546 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_14, Node, 'Node', 2, ())  #546 (line in Coconut source)
            if _coconut_match_check_2:  #546 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #546 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #546 (line in Coconut source)
                name = _coconut_match_set_name_name  #546 (line in Coconut source)
                children = _coconut_match_set_name_children  #546 (line in Coconut source)

                return ([_GroupStarted((groups, name)),]  #547 (line in Coconut source)
                    + _forest_steps(groups + (name,), cleanups, children)  #548 (line in Coconut source)
                    + [_GroupDone((groups, name)),])  #549 (line in Coconut source)

        if not _coconut_match_check_2:  #551 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #551 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #551 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #551 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #551 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NodeWithCleanup if TYPE_CHECKING or _coconut_type(NodeWithCleanup) is _coconut_type else _coconut_checkable(NodeWithCleanup)):  #551 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #551 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #551 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_17[0]  #551 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_17[1]  #551 (line in Coconut source)
                        if not _coconut_match_kwargs:  #551 (line in Coconut source)
                            _coconut_match_check_2 = True  #551 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #551 (line in Coconut source)
                        _coconut_match_check_2 = None  #551 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, NodeWithCleanup, 'NodeWithCleanup', 2, ())  #551 (line in Coconut source)
            if _coconut_match_check_2:  #551 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #551 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #551 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #551 (line in Coconut source)
                children = _coconut_match_set_name_children  #551 (line in Coconut source)

                return _coconut_tail_call_of(_forest_steps)(groups, ((cleanup, True),) + cleanups, children)  #552 (line in Coconut source)

        if not _coconut_match_check_2:  #553 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #553 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #553 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #553 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #553 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Leaf if TYPE_CHECKING or _coconut_type(Leaf) is _coconut_type else _coconut_checkable(Leaf)):  #553 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #553 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #553 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_19[0]  #553 (line in Coconut source)
                        if not _coconut_match_kwargs:  #553 (line in Coconut source)
                            _coconut_match_check_2 = True  #553 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #553 (line in Coconut source)
                        _coconut_match_check_2 = None  #553 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, Leaf, 'Leaf', 1, ())  #553 (line in Coconut source)
            if _coconut_match_check_2:  #553 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #553 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #553 (line in Coconut source)
                item = _coconut_match_set_name_item  #553 (line in Coconut source)

                return [_Example((groups, item.itemRequirement), item, cleanups),]  #554 (line in Coconut source)



        if not _coconut_match_check_2:  #544 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _steps', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #544 (line in Coconut source)




def _forest_steps(  #558 (line in Coconut source)
    groups: T.Tuple[str, ...],  #559 (line in Coconut source)
    cleanups: _Cleanups,  #560 (line in Coconut source)
    forest: Forest  #561 (line in Coconut source)
    ) -> T.List[_Step]:  #562 (line in Coconut source)
    _coconut_where_not_last_0 = tuple(((cleanup, False) for cleanup, _ in cleanups))  #567 (line in Coconut source)


    return [  #563 (line in Coconut source)
        step for i, tree in enumerate(forest)  #564 (line in Coconut source)
        for step in _steps(groups, cleanups if i == len(forest) - 1 else _coconut_where_not_last_0, tree)]  #565 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forest_steps)  #558 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def _with_result(func: _coconut.typing.Callable[[ResultStatus], ResultStatus], item: Item) -> Item:  #570 (line in Coconut source)
    """item, but with a different result."""  #571 (line in Coconut source)
    return _coconut_tail_call_of(item._replace)(itemExample=lambda params, hook:  #572 (line in Coconut source)
        ((fmap)(lambda result: Result(result.resultInfo, func(result.resultStatus)),  #574 (line in Coconut source)
        item.itemExample(params, hook))))  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_result)  #570 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def _fail_with(reason: str, status: ResultStatus) -> ResultStatus:  #578 (line in Coconut source)
    if (isinstance)(status, Failure):  #579 (line in Coconut source)
        return status  #579 (line in Coconut source)
    return _coconut_tail_call_of(Failure)(nothing, Reason(reason))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_with)  #578 (line in Coconut source)


if TYPE_CHECKING:  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    def _fail_pending(status: ResultStatus) -> ResultStatus:  #582 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #584 (line in Coconut source)
        if _coconut.isinstance(status, Pending):  #584 (line in Coconut source)
            location = _coconut.data_fields_tuple(_coconut.fields_of(Pending)(status))[0]  #584 (line in Coconut source)
            return Failure(  #584 (line in Coconut source)
                location, Reason("item is pending; failing due to --fail-on=pending"))  #585 (line in Coconut source)
        return status  #587 (line in Coconut source)


else:  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    @_coconut_match_params('0 status', {"status": 'ResultStatus', "return": 'ResultStatus'})  #582 (line in Coconut source)
    def _fail_pending(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #582 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #582 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #582 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #582 (line in Coconut source)
        if not _coconut_match_check_3:  #584 (line in Coconut source)
            if _coconut_match_args_len == 1:  #584 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #584 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Pending if TYPE_CHECKING or _coconut_type(Pending) is _coconut_type else _coconut_checkable(Pending)):  #584 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #584 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #584 (line in Coconut source)
                        _coconut_match_set_name_location = _coconut_match_temp_21[0]  #584 (line in Coconut source)
                        if not _coconut_match_kwargs:  #584 (line in Coconut source)
                            _coconut_match_check_3 = True  #584 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #584 (line in Coconut source)
                        _coconut_match_check_3 = None  #584 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_20, Pending, 'Pending', 2, ())  #584 (line in Coconut source)
            if _coconut_match_check_3:  #584 (line in Coconut source)
                location = _coconut_match_set_name_location  #584 (line in Coconut source)

                return _coconut_tail_call_of(Failure)(  #584 (line in Coconut source)
                    location, Reason("item is pending; failing due to --fail-on=pending"))  #585 (line in Coconut source)

        if not _coconut_match_check_3:  #587 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)):  #587 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #587 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_22  #587 (line in Coconut source)
                if not _coconut_match_kwargs:  #587 (line in Coconut source)
                    _coconut_match_check_3 = True  #587 (line in Coconut source)
            if _coconut_match_check_3:  #587 (line in Coconut source)
                status = _coconut_match_set_name_status  #587 (line in Coconut source)

                return status  #587 (line in Coconut source)



        if not _coconut_match_check_3:  #582 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fail_pending', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #582 (line in Coconut source)




@_coconut_tco  #590 (line in Coconut source)
def _prepare_item(config: Config, item: Item) -> Item:  #590 (line in Coconut source)
    """item, as the options that make things fail say, and with a description."""  #591 (line in Coconut source)
    problems = [(  #592 (line in Coconut source)
            config.configFailOnEmptyDescription and not item.itemRequirement,  #594 (line in Coconut source)
            _coconut_partial(_fail_with,  #595 (line in Coconut source)
                "item has no description; failing due to --fail-on=empty-description")), (  #596 (line in Coconut source)
            config.configFailOnFocused and item.itemIsFocused,  #600 (line in Coconut source)
            _coconut_partial(_fail_with, "item is focused; failing due to --fail-on=focused")),  #601 (line in Coconut source)
        (config.configFailOnPending, _fail_pending)]  #603 (line in Coconut source)
    named = item._replace(  #605 (line in Coconut source)
        itemRequirement=item.itemRequirement or "(unspecified behavior)")  #606 (line in Coconut source)
    checked = reduce(  #608 (line in Coconut source)
        lambda x, func: _with_result(func, x),  #609 (line in Coconut source)
        [func for applies, func in problems if applies],  #610 (line in Coconut source)
        named)  #611 (line in Coconut source)
    if config.configDryRun:  #615 (line in Coconut source)
        return _coconut_tail_call_of(checked._replace)(itemExample=const(IO.__pure__(Result("", Success()))))  #614 (line in Coconut source)
    return checked  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepare_item)  #590 (line in Coconut source)


def _selected(config: Config, path: Path, item: Item) -> bool:  #620 (line in Coconut source)
    """Whether to run item."""  #621 (line in Coconut source)
    return item.itemIsFocused and all((pred(path) for pred in config.configFilterPredicate)) and not any(  #622 (line in Coconut source)
        (pred(path) for pred in config.configSkipPredicate))  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selected)  #620 (line in Coconut source)


if TYPE_CHECKING:  #627 (line in Coconut source)
    @_coconut_tco  #627 (line in Coconut source)
    def _shuffle_tree(rng: _random.Random, tree: Tree) -> Tree:  #627 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #629 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #630 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #629 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[0]  #629 (line in Coconut source)
            _coconut_case_children_2 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[1]  #629 (line in Coconut source)
            return Node(name, _shuffle(rng, _coconut_case_children_2))  #629 (line in Coconut source)
        if _coconut.isinstance(tree, NodeWithCleanup):  #630 (line in Coconut source)
            cleanup = _coconut.data_fields_tuple(_coconut.fields_of(NodeWithCleanup)(tree))[0]  #630 (line in Coconut source)
            _coconut_case_children_3 = _coconut.data_fields_tuple(_coconut.fields_of(NodeWithCleanup)(tree))[1]  #630 (line in Coconut source)
            return NodeWithCleanup(  #630 (line in Coconut source)
                cleanup, _shuffle(rng, _coconut_case_children_3))  #631 (line in Coconut source)
        leaf = tree  #633 (line in Coconut source)
        return leaf  #633 (line in Coconut source)


else:  #627 (line in Coconut source)
    @_coconut_tco  #627 (line in Coconut source)
    @_coconut_match_params('2 rng, tree', {"rng": '_random.Random', "tree": 'Tree', "return": 'Tree'})  #627 (line in Coconut source)
    def _shuffle_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #627 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #627 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #627 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #627 (line in Coconut source)
        if not _coconut_match_check_4:  #629 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rng" not in _coconut_match_kwargs):  #629 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_args[0]  #629 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #629 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node)):  #629 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Node, 'Node', 2)  # type: _coconut_matched_fields  #629 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #629 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #629 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_24[1]  #629 (line in Coconut source)
                        if not _coconut_match_kwargs:  #629 (line in Coconut source)
                            _coconut_match_check_4 = True  #629 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #629 (line in Coconut source)
                        _coconut_match_check_4 = None  #629 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_23, Node, 'Node', 2, ())  #629 (line in Coconut source)
            if _coconut_match_check_4:  #629 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #629 (line in Coconut source)
                name = _coconut_match_set_name_name  #629 (line in Coconut source)
                children = _coconut_match_set_name_children  #629 (line in Coconut source)

                return _coconut_tail_call_of(Node)(name, _shuffle(rng, children))  #629 (line in Coconut source)

        if not _coconut_match_check_4:  #630 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rng" not in _coconut_match_kwargs):  #630 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_args[0]  #630 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #630 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, NodeWithCleanup if TYPE_CHECKING or _coconut_type(NodeWithCleanup) is _coconut_type else _coconut_checkable(NodeWithCleanup)):  #630 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #630 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #630 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_26[0]  #630 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_26[1]  #630 (line in Coconut source)
                        if not _coconut_match_kwargs:  #630 (line in Coconut source)
                            _coconut_match_check_4 = True  #630 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #630 (line in Coconut source)
                        _coconut_match_check_4 = None  #630 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_25, NodeWithCleanup, 'NodeWithCleanup', 2, ())  #630 (line in Coconut source)
            if _coconut_match_check_4:  #630 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #630 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #630 (line in Coconut source)
                children = _coconut_match_set_name_children  #630 (line in Coconut source)

                return _coconut_tail_call_of(NodeWithCleanup)(  #630 (line in Coconut source)
                    cleanup, _shuffle(rng, children))  #631 (line in Coconut source)

        if not _coconut_match_check_4:  #633 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)):  #633 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #633 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_match_temp_27  #633 (line in Coconut source)
                if not _coconut_match_kwargs:  #633 (line in Coconut source)
                    _coconut_match_check_4 = True  #633 (line in Coconut source)
            if _coconut_match_check_4:  #633 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #633 (line in Coconut source)

                return leaf  #633 (line in Coconut source)



        if not _coconut_match_check_4:  #627 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shuffle_tree', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #627 (line in Coconut source)




def _shuffle(rng: _random.Random, forest: Forest) -> Forest:  #636 (line in Coconut source)
    return tuple((_shuffle_tree(rng, tree) for tree in rng.sample(forest, len(forest))))  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shuffle)  #636 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def _prepare(config: Config, seed: int, forest: Forest) -> Forest:  #640 (line in Coconut source)
    """The examples to run, in order."""  #641 (line in Coconut source)
    _coconut_where_prepared_0 = tuple((_map_items(_coconut_partial(_prepare_item, config), tree) for tree in forest))  #645 (line in Coconut source)
    _coconut_where_focused_0 = _coconut_where_prepared_0 if config.configFocusedOnly else _focus_forest(_coconut_where_prepared_0)  #646 (line in Coconut source)
    _coconut_where_selected_0 = _filter_forest(_coconut_partial(_selected, config), (), _coconut_where_focused_0)  #647 (line in Coconut source)


    if config.configRandomize:  #643 (line in Coconut source)
        return _coconut_tail_call_of(_shuffle)(_random.Random(seed), _coconut_where_selected_0)  #643 (line in Coconut source)
    return _coconut_where_selected_0  #643 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepare)  #640 (line in Coconut source)


@do  #650 (line in Coconut source)
@_coconut_lazy_annotated  #651 (line in Coconut source)
async def _timed(action: IO[Result]) -> IO[(_coconut.typing.Tuple[float, Result])]:  #651 (line in Coconut source)
    start = await IO(_time.monotonic)  #652 (line in Coconut source)
    result = await safeEvaluate(action)  #653 (line in Coconut source)
    end = await IO(_time.monotonic)  #654 (line in Coconut source)
    return pure((end - start, result))  #655 (line in Coconut source)



if TYPE_CHECKING:  #658 (line in Coconut source)
    _Timed = _coconut.TypeAliasType("_Timed", '(_coconut.typing.Tuple[float, Result])')  # type: _coconut.typing.TypeAlias  #658 (line in Coconut source)
else:  #658 (line in Coconut source)
    _Timed = _coconut_type_alias('_Timed', '(_coconut.typing.Tuple[float, Result])', _coconut.globals())  #658 (line in Coconut source)



@_coconut_tco  #661 (line in Coconut source)
def _start_job(sem: QSem, params: Params, step: _Example) -> IO[Async[_Timed]]:  #661 (line in Coconut source)
    return _coconut_tail_call_of(async_)(  #662 (line in Coconut source)
        bracket_(  #663 (line in Coconut source)
            waitQSem(sem),  #664 (line in Coconut source)
            signalQSem(sem),  #665 (line in Coconut source)
            _timed(step.item.itemExample(params, _no_hook))))  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_job)  #661 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def _no_hook(run: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[T.Any]:  #671 (line in Coconut source)
    return _coconut_tail_call_of(run)(())  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_hook)  #671 (line in Coconut source)


if TYPE_CHECKING:  #674 (line in Coconut source)
    @_coconut_tco  #674 (line in Coconut source)
    def _merged(result: Result, cleanup: ResultStatus) -> Result:  #674 (line in Coconut source)
        """A result, after a cleanup's."""  #674 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #674 (line in Coconut source)
            if _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Success, 0)[0] or Success) or _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Pending, 2)[0] or Pending) and _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Failure, 2)[0] or Failure):  #674 (line in Coconut source)
                pass  #674 (line in Coconut source)
            elif _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Pending, 2)[0] or Pending):  #674 (line in Coconut source)
                _coconut.match_unhandled(cleanup)  #674 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #674 (line in Coconut source)
                    pass  #674 (line in Coconut source)
                else:  #674 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #674 (line in Coconut source)
            elif _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Failure, 2)[0] or Failure):  #674 (line in Coconut source)
                _coconut.match_unhandled(cleanup)  #674 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(cleanup))[1]  #674 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #674 (line in Coconut source)
                    pass  #674 (line in Coconut source)
                else:  #674 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #674 (line in Coconut source)
            else:  #674 (line in Coconut source)
                _coconut.match_unhandled(cleanup)  #674 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #674 (line in Coconut source)
                    pass  #674 (line in Coconut source)
                else:  #674 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #674 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Success, 'Success', 0)  # type: _coconut_matched_fields  #677 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #678 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #678 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #680 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #680 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Error, 'Error', 2)  # type: _coconut_matched_fields  #680 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #684 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Success, _coconut.typing.cast(Success, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #677 (line in Coconut source)
        if _coconut.is_instance(cleanup, _coconut_case_instance_0):  #677 (line in Coconut source)
            return result  #677 (line in Coconut source)
        if _coconut.isinstance(result, Result) and _coconut.bool():  #678 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(result))[1]  #678 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Failure)  #678 (line in Coconut source)
            _coconut_case_result_0 = result  #678 (line in Coconut source)
            return _coconut_case_result_0  #678 (line in Coconut source)
        _coconut_case_item_2 = result  #679 (line in Coconut source)
        if _coconut.isinstance(cleanup, Pending) and _coconut.bool():  #679 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Result)  #679 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(_coconut_case_item_2))[1]  #679 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Pending)  #679 (line in Coconut source)
            _coconut_case_result_1 = _coconut_case_item_2  #679 (line in Coconut source)
            return _coconut_case_result_1  #679 (line in Coconut source)
        if _coconut.isinstance(result, Result) and _coconut.isinstance(cleanup, Failure) and _coconut.bool():  #680 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(cleanup))[1]  #680 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Error)  #680 (line in Coconut source)
            _coconut_case_info_0 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(result))[0]  #680 (line in Coconut source)
            location = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(cleanup))[0]  #680 (line in Coconut source)
            preface = _coconut.data_fields_tuple(_coconut.fields_of(Error)(_coconut_case_item_4))[0]  #680 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Error)(_coconut_case_item_4))[1]  #680 (line in Coconut source)
            return Result(  #681 (line in Coconut source)
                _coconut_case_info_0, Failure(location, Error((alt)(preface, Just("in afterAll-hook:")), exc)))  #682 (line in Coconut source)
        if _coconut.isinstance(result, Result):  #684 (line in Coconut source)
            status = _coconut_sentinel  #684 (line in Coconut source)
            _coconut_case_info_1 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(result))[0]  #684 (line in Coconut source)
            return Result(_coconut_case_info_1, status)  #684 (line in Coconut source)


        raise _coconut.NotImplementedError  #674 (line in Coconut source)
else:  #674 (line in Coconut source)
    @_coconut_tco  #674 (line in Coconut source)
    @_coconut_match_params('2 result, cleanup', {"result": 'Result', "cleanup": 'ResultStatus', "return": 'Result'})  #674 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #674 (line in Coconut source)
        """A result, after a cleanup's."""  #674 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #674 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #674 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #674 (line in Coconut source)
        if not TYPE_CHECKING:  #674 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_sentinel  #674 (line in Coconut source)
        if not _coconut_match_check_5:  #677 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #677 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[0]  #677 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #677 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #677 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Success, 'Success', 0)  # type: _coconut_matched_fields  #677 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #677 (line in Coconut source)
                        if not _coconut_match_kwargs:  #677 (line in Coconut source)
                            _coconut_match_check_5 = True  #677 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #677 (line in Coconut source)
                        _coconut_match_check_5 = None  #677 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_29, Success, 'Success', 0, ())  #677 (line in Coconut source)
            if _coconut_match_check_5:  #677 (line in Coconut source)
                result = _coconut_match_set_name_result  #677 (line in Coconut source)

                return result  #677 (line in Coconut source)

        if not _coconut_match_check_5:  #678 (line in Coconut source)
            if not TYPE_CHECKING:  #678 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result))) if _coconut_match_args_len == 2 else False  #678 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #678 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #678 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[0]  #678 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #678 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result))):  #678 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_31, Result, 'Result', 2)  # type: _coconut_matched_fields  #678 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #678 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_temp_28[1]  #678 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_32, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #678 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #678 (line in Coconut source)
                                if _coconut_match_temp_33 is not None:  #678 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #678 (line in Coconut source)
                                        _coconut_match_check_5 = True  #678 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #678 (line in Coconut source)
                                    _coconut_match_check_5 = None  #678 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_32, Failure, 'Failure', 2, ())  #678 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #678 (line in Coconut source)
                            _coconut_match_check_5 = None  #678 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_31, Result, 'Result', 2, ())  #678 (line in Coconut source)
                if _coconut_match_check_5:  #678 (line in Coconut source)
                    result = _coconut_match_set_name_result  #678 (line in Coconut source)

                    return result  #678 (line in Coconut source)

        if not _coconut_match_check_5:  #679 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #679 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #679 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[0]  #679 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #679 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #679 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_34, Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result)))) and (_coconut.isinstance(_coconut_match_temp_35, Pending if TYPE_CHECKING or _coconut_type(Pending) is _coconut_type else _coconut_checkable(Pending))):  #679 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Result, 'Result', 2) if TYPE_CHECKING or _coconut_match_temp_28 is not _coconut_match_temp_34 else _coconut_match_temp_34  # type: _coconut_matched_fields  #679 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
                        if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_37 is not None):  #679 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_36[1]  #679 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_38, Pending if TYPE_CHECKING or _coconut_type(Pending) is _coconut_type else _coconut_checkable(Pending)):  #679 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
                                if _coconut_match_temp_39 is not None:  #679 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #679 (line in Coconut source)
                                        _coconut_match_check_5 = True  #679 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #679 (line in Coconut source)
                                    _coconut_match_check_5 = None  #679 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_38, Pending, 'Pending', 2, ())  #679 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #679 (line in Coconut source)
                            _coconut_match_check_5 = None  #679 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_34, Result, 'Result', 2, ())  #679 (line in Coconut source)
                if _coconut_match_check_5:  #679 (line in Coconut source)
                    result = _coconut_match_set_name_result  #679 (line in Coconut source)

                    return result  #679 (line in Coconut source)

        if not _coconut_match_check_5:  #680 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #680 (line in Coconut source)
                if _coconut_match_args_len == 2:  #680 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #680 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1]  #680 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_40, Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result)))) and (_coconut.isinstance(_coconut_match_temp_41, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure))):  #680 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Result, 'Result', 2) if TYPE_CHECKING or _coconut_match_temp_28 is not _coconut_match_temp_40 else _coconut_match_temp_40  # type: _coconut_matched_fields  #680 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #680 (line in Coconut source)
                        if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #680 (line in Coconut source)
                            _coconut_match_set_name_info = _coconut_match_temp_42[0]  #680 (line in Coconut source)
                            _coconut_match_set_name_location = _coconut_match_temp_43[0]  #680 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43[1]  #680 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_44, Error if TYPE_CHECKING or _coconut_type(Error) is _coconut_type else _coconut_checkable(Error)):  #680 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Error, 'Error', 2)  # type: _coconut_matched_fields  #680 (line in Coconut source)
                                if _coconut_match_temp_45 is not None:  #680 (line in Coconut source)
                                    _coconut_match_set_name_preface = _coconut_match_temp_45[0]  #680 (line in Coconut source)
                                    _coconut_match_set_name_exc = _coconut_match_temp_45[1]  #680 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #680 (line in Coconut source)
                                        _coconut_match_check_5 = True  #680 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #680 (line in Coconut source)
                                    _coconut_match_check_5 = None  #680 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_44, Error, 'Error', 2, ())  #680 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #680 (line in Coconut source)
                            _coconut_match_check_5 = None  #680 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_40, Result, 'Result', 2, ())  #680 (line in Coconut source)
                if _coconut_match_check_5:  #680 (line in Coconut source)
                    info = _coconut_match_set_name_info  #680 (line in Coconut source)
                    location = _coconut_match_set_name_location  #680 (line in Coconut source)
                    preface = _coconut_match_set_name_preface  #680 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #680 (line in Coconut source)

                    return _coconut_tail_call_of(Result)(  #681 (line in Coconut source)
                        info, Failure(location, Error((alt)(preface, Just("in afterAll-hook:")), exc)))  #682 (line in Coconut source)

        if not _coconut_match_check_5:  #684 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #684 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #684 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #684 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_28 is _coconut_match_temp_46 or _coconut.isinstance(_coconut_match_temp_46, Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result))):  #684 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Result, 'Result', 2) if TYPE_CHECKING or _coconut_match_temp_28 is not _coconut_match_temp_46 else _coconut_match_temp_46  # type: _coconut_matched_fields  #684 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_47  #684 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #684 (line in Coconut source)
                        _coconut_match_set_name_info = _coconut_match_temp_48[0]  #684 (line in Coconut source)
                        if not _coconut_match_kwargs:  #684 (line in Coconut source)
                            _coconut_match_check_5 = True  #684 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #684 (line in Coconut source)
                        _coconut_match_check_5 = None  #684 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_46, Result, 'Result', 2, ())  #684 (line in Coconut source)
            if _coconut_match_check_5:  #684 (line in Coconut source)
                info = _coconut_match_set_name_info  #684 (line in Coconut source)
                status = _coconut_match_set_name_status  #684 (line in Coconut source)

                return _coconut_tail_call_of(Result)(info, status)  #684 (line in Coconut source)



        if not _coconut_match_check_5:  #674 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merged', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #674 (line in Coconut source)




@do  #687 (line in Coconut source)
@_coconut_lazy_annotated  #688 (line in Coconut source)
async def _clean_up(  #688 (line in Coconut source)
    fail_fast: bool,  #689 (line in Coconut source)
    timed: _Timed,  #690 (line in Coconut source)
    cleanup: (_coconut.typing.Tuple[IO[T.Any], bool])  #691 (line in Coconut source)
    ) -> IO[_Timed]:  #692 (line in Coconut source)
    """Runs a cleanup after an example, if it's the last one to run in the group."""  #693 (line in Coconut source)
    action, is_last = cleanup  #694 (line in Coconut source)
    seconds, result = timed  #695 (line in Coconut source)
    if not is_last and not (fail_fast and (isinstance)(result.resultStatus, Failure)):  #696 (line in Coconut source)
        return pure(timed)  #697 (line in Coconut source)
    more_seconds, cleaned = await _timed((fmap)(const(Result("", Success())), action))  #698 (line in Coconut source)
    return pure((seconds + more_seconds, _merged(result, cleaned.resultStatus)))  #699 (line in Coconut source)



if TYPE_CHECKING:  #702 (line in Coconut source)
    @_coconut_tco  #702 (line in Coconut source)
    def _located(item: Item, status: ResultStatus) -> ResultStatus:  #702 (line in Coconut source)
        """A failure that doesn't know where it is happened where the example is."""  #702 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #705 (line in Coconut source)
        if _coconut.isinstance(status, Failure):  #705 (line in Coconut source)
            location = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(status))[0]  #705 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(status))[1]  #705 (line in Coconut source)
            return Failure(  #705 (line in Coconut source)
                (alt)  #706 (line in Coconut source)
                (  #705 (line in Coconut source)
                location, item.itemLocation), reason)  #706 (line in Coconut source)
        return status  #708 (line in Coconut source)


else:  #702 (line in Coconut source)
    @_coconut_tco  #702 (line in Coconut source)
    @_coconut_match_params('0 item, status', {"item": 'Item', "status": 'ResultStatus', "return": 'ResultStatus'})  #702 (line in Coconut source)
    def _located(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #702 (line in Coconut source)
        """A failure that doesn't know where it is happened where the example is."""  #702 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #702 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #702 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #702 (line in Coconut source)
        if not _coconut_match_check_6:  #705 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("item" not in _coconut_match_kwargs):  #705 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[0]  #705 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #705 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #705 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #705 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #705 (line in Coconut source)
                        _coconut_match_set_name_location = _coconut_match_temp_50[0]  #705 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_50[1]  #705 (line in Coconut source)
                        if not _coconut_match_kwargs:  #705 (line in Coconut source)
                            _coconut_match_check_6 = True  #705 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #705 (line in Coconut source)
                        _coconut_match_check_6 = None  #705 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_49, Failure, 'Failure', 2, ())  #705 (line in Coconut source)
            if _coconut_match_check_6:  #705 (line in Coconut source)
                item = _coconut_match_set_name_item  #705 (line in Coconut source)
                location = _coconut_match_set_name_location  #705 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #705 (line in Coconut source)

                return _coconut_tail_call_of(Failure)(  #705 (line in Coconut source)
                    (alt)  #706 (line in Coconut source)
                    (  #705 (line in Coconut source)
                    location, item.itemLocation), reason)  #706 (line in Coconut source)

        if not _coconut_match_check_6:  #708 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #708 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #708 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_51  #708 (line in Coconut source)
                if not _coconut_match_kwargs:  #708 (line in Coconut source)
                    _coconut_match_check_6 = True  #708 (line in Coconut source)
            if _coconut_match_check_6:  #708 (line in Coconut source)
                status = _coconut_match_set_name_status  #708 (line in Coconut source)

                return status  #708 (line in Coconut source)



        if not _coconut_match_check_6:  #702 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _located', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #702 (line in Coconut source)




@_coconut_tco  #711 (line in Coconut source)
def _params(config: Config, seed: int) -> Params:  #711 (line in Coconut source)
    """How to run properties."""  #712 (line in Coconut source)
    return _coconut_tail_call_of(Params)(stdArgs._replace(seed=seed, **{name: n for name, option in [  #713 (line in Coconut source)
        ("maxSuccess", config.configQuickCheckMaxSuccess),  #714 (line in Coconut source)
        ("maxDiscardRatio", config.configQuickCheckMaxDiscardRatio),  #715 (line in Coconut source)
        ("maxSize", config.configQuickCheckMaxSize),  #716 (line in Coconut source)
        ("maxShrinks", config.configQuickCheckMaxShrinks)  #717 (line in Coconut source)
        ] for n in option}))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params)  #711 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def _format_config(  #721 (line in Coconut source)
    config: Config,  #722 (line in Coconut source)
    seed: int,  #723 (line in Coconut source)
    total: int,  #724 (line in Coconut source)
    results: T.Any  #725 (line in Coconut source)
    ) -> FormatConfig:  #726 (line in Coconut source)
    """What the formatter gets, which depends on what the terminal can do."""  #727 (line in Coconut source)
    env = _os.environ  #728 (line in Coconut source)
    github = env.get("GITHUB_ACTIONS") == "true"  #729 (line in Coconut source)
    terminal = _sys.stdout.isatty()  #730 (line in Coconut source)
    color = next(  #731 (line in Coconut source)
        iter(config.configColorMode), github or (terminal and "NO_COLOR" not in env))  #732 (line in Coconut source)
    encoding = (getattr(_sys.stdout, "encoding", None) or "").lower()  #734 (line in Coconut source)
    return _coconut_tail_call_of(FormatConfig)(  #735 (line in Coconut source)
        write=_write,  #736 (line in Coconut source)
        results=results,  #737 (line in Coconut source)
        startTime=_time.monotonic(),  #738 (line in Coconut source)
        startCPUTime=_time.process_time(),  #739 (line in Coconut source)
        useColor=color,  #740 (line in Coconut source)
        reportProgress=color and terminal and not github,  #741 (line in Coconut source)
        outputUnicode=next(iter(config.configUnicodeMode), encoding.startswith("utf")),  #742 (line in Coconut source)
        useDiff=config.configDiff,  #743 (line in Coconut source)
        diffContext=config.configDiffContext,  #744 (line in Coconut source)
        printTimes=config.configTimes,  #745 (line in Coconut source)
        printCpuTime=config.configPrintCpuTime,  #746 (line in Coconut source)
        usedSeed=seed,  #747 (line in Coconut source)
        expectedTotalCount=total,  #748 (line in Coconut source)
        expertMode=config.configExpertMode)  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_config)  #721 (line in Coconut source)


def _write(text: str) -> Unit:  #753 (line in Coconut source)
    write_report(text)  #754 (line in Coconut source)
    _sys.stdout.flush()  #755 (line in Coconut source)
    return ()  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #753 (line in Coconut source)


class _Run(_coconut.NamedTuple("_Run", [("formatter", 'Formatter'), ("format_config", 'FormatConfig'), ("params", 'Params'), ("fail_fast", 'bool'), ("jobs", 'T.Mapping[int, Async[_Timed]]')])):  #759 (line in Coconut source)
    """A run of a spec, with the examples that are already running, by their steps' numbers."""  #766 (line in Coconut source)

    __slots__ = ()  #759 (line in Coconut source)
    _coconut_is_data = True  #759 (line in Coconut source)
    __match_args__ = ('formatter', 'format_config', 'params', 'fail_fast', 'jobs')  #759 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #759 (line in Coconut source)
    def __eq__(self, other):  #759 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #759 (line in Coconut source)
    def __hash__(self):  #759 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #759 (line in Coconut source)
    if not TYPE_CHECKING:  #759 (line in Coconut source)
        formatter: Formatter  #759 (line in Coconut source)
        format_config: FormatConfig  #759 (line in Coconut source)
        params: Params  #759 (line in Coconut source)
        fail_fast: bool  #759 (line in Coconut source)
        jobs: T.Mapping[int, Async[_Timed]]  #759 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #759 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #759 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #759 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #759 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #759 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter, format_config, params, fail_fast, jobs,) = _coconut.data_field_getters(5)  #759 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #759 (line in Coconut source)

    @_coconut_tco  #768 (line in Coconut source)
    def format(self, action: _F.FormatM[T.Any]) -> IO[T.Any]:  #768 (line in Coconut source)
        return _coconut_tail_call_of(action.runFormatM)(  #768 (line in Coconut source)
            self.format_config)  #769 (line in Coconut source)


    if TYPE_CHECKING:  #772 (line in Coconut source)
        @_coconut_tco  #772 (line in Coconut source)
        def step(self, i: int, step: _Step) -> IO[bool]:  #772 (line in Coconut source)
            """Does a step, and says whether to stop after it."""  #772 (line in Coconut source)

            if _coconut.isinstance(step, _GroupStarted):  #775 (line in Coconut source)
                _coconut_case_path_0 = step.path  #776 (line in Coconut source)
                return ((seqM)(self.format(self.formatter.formatterGroupStarted(_coconut_case_path_0)), pure(False)))  #776 (line in Coconut source)
            if _coconut.isinstance(step, _GroupDone):  #778 (line in Coconut source)
                _coconut_case_path_1 = step.path  #779 (line in Coconut source)
                return ((seqM)(self.format(self.formatter.formatterGroupDone(_coconut_case_path_1)), pure(False)))  #779 (line in Coconut source)
            example = step  #781 (line in Coconut source)
            return self.example(i, example)  #781 (line in Coconut source)

    else:  #772 (line in Coconut source)
        @_coconut_tco  #772 (line in Coconut source)
        @_coconut_match_params('3 self, i, step', {"i": 'int', "step": '_Step', "return": 'IO[bool]'}, classdict=_coconut.locals())  #772 (line in Coconut source)
        def step(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #772 (line in Coconut source)
            """Does a step, and says whether to stop after it."""  #772 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #772 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #772 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #772 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #772 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #772 (line in Coconut source)
            if not _coconut_match_check_7:  #775 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("self" not in _coconut_match_kwargs):  #775 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #775 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[2]  #775 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, _GroupStarted):  #775 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is _GroupStarted and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, _GroupStarted, '_GroupStarted', 1)  #775 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #775 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_53[0]  #775 (line in Coconut source)
                            if not _coconut_match_kwargs:  #775 (line in Coconut source)
                                _coconut_match_check_7 = True  #775 (line in Coconut source)
                if _coconut_match_check_7:  #775 (line in Coconut source)
                    self = _coconut_match_set_name_self  #775 (line in Coconut source)
                    path = _coconut_match_set_name_path  #775 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(self.format(self.formatter.formatterGroupStarted(path)), pure(False))  #776 (line in Coconut source)

            if not _coconut_match_check_7:  #778 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("self" not in _coconut_match_kwargs):  #778 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #778 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[2]  #778 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, _GroupDone):  #778 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is _GroupDone and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, _GroupDone, '_GroupDone', 1)  #778 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #778 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_55[0]  #778 (line in Coconut source)
                            if not _coconut_match_kwargs:  #778 (line in Coconut source)
                                _coconut_match_check_7 = True  #778 (line in Coconut source)
                if _coconut_match_check_7:  #778 (line in Coconut source)
                    self = _coconut_match_set_name_self  #778 (line in Coconut source)
                    path = _coconut_match_set_name_path  #778 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(self.format(self.formatter.formatterGroupDone(path)), pure(False))  #779 (line in Coconut source)

            if not _coconut_match_check_7:  #781 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #781 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #781 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #781 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #781 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_56  #781 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_57  #781 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_58  #781 (line in Coconut source)
                    if not _coconut_match_kwargs:  #781 (line in Coconut source)
                        _coconut_match_check_7 = True  #781 (line in Coconut source)
                if _coconut_match_check_7:  #781 (line in Coconut source)
                    self = _coconut_match_set_name_self  #781 (line in Coconut source)
                    i = _coconut_match_set_name_i  #781 (line in Coconut source)
                    example = _coconut_match_set_name_example  #781 (line in Coconut source)

                    return _coconut_tail_call_of(self.example)(i, example)  #781 (line in Coconut source)


            if _coconut_match_check_7 is False:  #772 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def step', _coconut_match_args, _coconut_match_kwargs)  #772 (line in Coconut source)




    @do  #783 (line in Coconut source)
    @_coconut_lazy_annotated_method  #784 (line in Coconut source)
    async def example(self, i: int, step: T.Any) -> IO[bool]:  #784 (line in Coconut source)
        path, item, cleanups = step  #785 (line in Coconut source)
        await self.format(self.formatter.formatterItemStarted(path))  #786 (line in Coconut source)
        ran: _Timed = await (  #787 (line in Coconut source)
            wait(self.jobs[i])  #788 (line in Coconut source)
            if i in self.jobs  #789 (line in Coconut source)
            else _timed(item.itemExample(self.params, _no_hook)))  #790 (line in Coconut source)
        seconds, result = await foldM(_coconut_partial(_clean_up, self.fail_fast), ran, cleanups)  #792 (line in Coconut source)
        done = _F.Item(  #793 (line in Coconut source)
            item.itemLocation,  #794 (line in Coconut source)
            seconds,  #795 (line in Coconut source)
            result.resultInfo,  #796 (line in Coconut source)
            _located(item, result.resultStatus))  #797 (line in Coconut source)
        await modifyIORef(self.format_config.results, (_coconut_complex_partial(_coconut.operator.add, {1: ((path, done),)}, 2, ())))  #799 (line in Coconut source)
        await self.format(self.formatter.formatterItemDone(path, done))  #800 (line in Coconut source)
        return pure(self.fail_fast and (isinstance)(result.resultStatus, Failure))  #801 (line in Coconut source)


    @_coconut_tco  #803 (line in Coconut source)
    def all(self, steps: T.List[_Step]) -> IO[T.Any]:  #803 (line in Coconut source)
        """Does all of the steps, until one says to stop."""  #804 (line in Coconut source)
        return _coconut_tail_call_of(loopM)(lambda i: pure(Right(())) if i == len(steps) else (  #805 (line in Coconut source)
            (fmap)(lambda stop: Right(()) if stop else Left(i + 1), self.step(i, steps[i]))), 0)  #806 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter', 'format_config', 'params', 'fail_fast', 'jobs'))  #805 (line in Coconut source)

@do  #810 (line in Coconut source)
@_coconut_lazy_annotated  #811 (line in Coconut source)
async def runSpecForest(forest: Forest, config: Config) -> IO[T.List[(_coconut.typing.Tuple[Path, _F.Item])]]:  #811 (line in Coconut source)
    """
    runSpecForest :: [SpecTree ()] -> Config -> IO SpecResult
    """  #814 (line in Coconut source)
    seed = (await IO(  #815 (line in Coconut source)
        lambda: _random.randrange(2**31)) if  #816 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next(iter(config.configSeed), None)) is None else __coconut_none_coalesce_0__)  #815 (line in Coconut source)
    steps = _forest_steps((), (), _prepare(config, seed, forest))  #818 (line in Coconut source)
    examples = {i: step for i, step in enumerate(steps) if (_coconut.isinstance)(step, _Example)}  #819 (line in Coconut source)
    if config.configFailOnEmpty and not examples and _items(forest):  #820 (line in Coconut source)
        await IO(  #821 (line in Coconut source)
            lambda: _sys.stderr.write(  #822 (line in Coconut source)
                "all spec items have been filtered; failing due to --fail-on=empty\n"))  #823 (line in Coconut source)
        await exitFailure  #826 (line in Coconut source)
    results: T.Any = await newIORef(())  #827 (line in Coconut source)
    format_config = await IO(lambda: _format_config(config, seed, len(examples), results))  #828 (line in Coconut source)
    formatter = next(iter(config.configFormatter), checks)  #829 (line in Coconut source)
    params = _params(config, seed)  #830 (line in Coconut source)
    sem = await newQSem(  #831 (line in Coconut source)
        max(1, next(iter(config.configConcurrentJobs), _os.cpu_count() or 1)))  #832 (line in Coconut source)
    parallel = {  #834 (line in Coconut source)
        i: step  #835 (line in Coconut source)
        for i, step in examples.items()  #836 (line in Coconut source)
        if step.item.itemIsParallelizable == Just(True)}  #837 (line in Coconut source)
    started = {i: await _start_job(sem, params, step) for i, step in parallel.items()}  #839 (line in Coconut source)
    run = _Run(formatter, format_config, params, config.configFailFast, started)  #840 (line in Coconut source)
    await run.format(formatter.formatterStarted)  #841 (line in Coconut source)
    await (  #842 (line in Coconut source)
        (finally_)(  #845 (line in Coconut source)
        (finally_)(  #844 (line in Coconut source)
        run.all(steps),  #843 (line in Coconut source)
        cancelMany(started.values())),  #844 (line in Coconut source)
        run.format(formatter.formatterDone)))  #845 (line in Coconut source)
    finished = await readIORef(results)  #847 (line in Coconut source)
    failed = [path for path, item in finished if (isinstance)(item.itemResult, Failure)]  #848 (line in Coconut source)
    await mapM_(  #849 (line in Coconut source)
        lambda path: IO(lambda: _write_report(path, _Report(seed, failed))),  #850 (line in Coconut source)
        config.configFailureReport)  #851 (line in Coconut source)
    return pure(list(finished))  #853 (line in Coconut source)



def _summary(results: _coconut.typing.Iterable[(_coconut.typing.Tuple[Path, _F.Item])]) -> Summary:  #856 (line in Coconut source)
    _coconut_where_items_0 = [item for _, item in results]  #860 (line in Coconut source)


    return Summary(  #857 (line in Coconut source)
        len(_coconut_where_items_0), len([item for item in _coconut_where_items_0 if (isinstance)(item.itemResult, Failure)]))  #858 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summary)  #856 (line in Coconut source)


@_coconut_tco  #863 (line in Coconut source)
def evalSpec(spec: Spec) -> IO[Forest]:  #863 (line in Coconut source)
    """
    evalSpec :: Config -> SpecWith a -> IO (Config, [SpecTree a])
    -- (without the config, which a Spec can't change here)
    """  #867 (line in Coconut source)
    if TYPE_CHECKING:  #868 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(forest) for [_coconut_wildcard, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #868 (line in Coconut source)
    else:  #868 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #868 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #868 (line in Coconut source)
            if TYPE_CHECKING:  #868 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut.unmatched  #868 (line in Coconut source)
                forest = _coconut.unmatched  #868 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #868 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #868 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #868 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, forest))', _coconut_match_args, _coconut_match_kwargs)  #868 (line in Coconut source)
            _coconut_match_temp_59 = _coconut_match_args[0]  #868 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_59, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_59) == 2)):  #868 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, forest))', _coconut_match_args, _coconut_match_kwargs)  #868 (line in Coconut source)
            _coconut_match_set_name_forest = _coconut_match_temp_59[1]  #868 (line in Coconut source)
            if _coconut_match_kwargs:  #868 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, forest))', _coconut_match_args, _coconut_match_kwargs)  #868 (line in Coconut source)
            forest = _coconut_match_set_name_forest  #868 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #868 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #868 (line in Coconut source)
            return forest  #868 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(forest) for [_coconut_wildcard, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), spec.runSpecM)  #868 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalSpec)  #863 (line in Coconut source)


@_coconut_tco  #871 (line in Coconut source)
def runSpec(spec: Spec, config: Config=defaultConfig) -> IO[Summary]:  #871 (line in Coconut source)
    """
    runSpec :: Spec -> Config -> IO Summary
    -- without reading any options
    """  #875 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_summary, (bind)(evalSpec(spec), (lambda forest: runSpecForest(forest, config))))  #876 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSpec)  #871 (line in Coconut source)


@do  #879 (line in Coconut source)
@_coconut_lazy_annotated  #880 (line in Coconut source)
async def hspecWithResult(defaults: Config, spec: Spec) -> IO[Summary]:  #880 (line in Coconut source)
    """
    hspecWithResult :: Config -> Spec -> IO Summary
    """  #883 (line in Coconut source)
    args = await getArgs  #884 (line in Coconut source)
    config = await readConfig(defaults, args)  #885 (line in Coconut source)
    report = nothing if not config.configRerun else await IO(  #886 (line in Coconut source)
        lambda: next((_read_report(path) for path in config.configFailureReport), nothing))  #887 (line in Coconut source)
    forest = await evalSpec(spec)  #889 (line in Coconut source)
    results = await withArgs([], runSpecForest(forest, _apply_report(report, config)))  #890 (line in Coconut source)
    summary = _summary(results)  #891 (line in Coconut source)
    had_failed = any((r.paths for r in report))  #892 (line in Coconut source)
    return hspecWithResult(defaults, spec) if config.configRerunAllOnSuccess and had_failed and isSuccess(summary) else (  #893 (line in Coconut source)
        pure(summary))  #894 (line in Coconut source)



@_coconut_tco  #898 (line in Coconut source)
def hspecResult(spec: Spec) -> IO[Summary]:  #898 (line in Coconut source)
    """
    hspecResult :: Spec -> IO Summary
    """  #901 (line in Coconut source)
    return _coconut_tail_call_of(hspecWithResult)(defaultConfig, spec)  #902 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecResult)  #898 (line in Coconut source)


@_coconut_tco  #905 (line in Coconut source)
def hspecWith(config: Config, spec: Spec) -> IO[Unit]:  #905 (line in Coconut source)
    """
    hspecWith :: Config -> Spec -> IO ()
    """  #908 (line in Coconut source)
    return _coconut_tail_call_of((bind))(hspecWithResult(config, spec), evaluateSummary)  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecWith)  #905 (line in Coconut source)


@_coconut_tco  #912 (line in Coconut source)
def hspec(spec: Spec) -> IO[Unit]:  #912 (line in Coconut source)
    """
    hspec :: Spec -> IO ()
    -- runs a spec, shows the results, and exits with status 1 if anything failed
    """  #916 (line in Coconut source)
    return _coconut_tail_call_of(hspecWith)(defaultConfig, spec)  #917 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspec)  #912 (line in Coconut source)


__all__ = [  #920 (line in Coconut source)
    "readConfig",  #921 (line in Coconut source)
    "runSpecForest",  #922 (line in Coconut source)
    "hspecWithResult",  #923 (line in Coconut source)
    "hspec",  #924 (line in Coconut source)
    "runSpec",  #925 (line in Coconut source)
    "Summary",  #926 (line in Coconut source)
    "isSuccess",  #927 (line in Coconut source)
    "evaluateSummary",  #928 (line in Coconut source)
    "Config",  #929 (line in Coconut source)
    "defaultConfig",  #930 (line in Coconut source)
    "configAddFilter",  #931 (line in Coconut source)
    "filterPredicate",  #932 (line in Coconut source)
    "evalSpec",  #933 (line in Coconut source)
    "hspecResult",  #934 (line in Coconut source)
    "hspecWith"]  #935 (line in Coconut source)
