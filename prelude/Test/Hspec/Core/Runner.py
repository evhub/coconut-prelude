#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc61adb22

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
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


class Summary(_coconut.typing.NamedTuple("Summary", [("summaryExamples", 'int'), ("summaryFailures", 'int')])):  #75 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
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


class Config(_coconut.typing.NamedTuple("Config", [("configIgnoreConfigFile", 'bool'), ("configDryRun", 'bool'), ("configFocusedOnly", 'bool'), ("configFailOnEmpty", 'bool'), ("configFailOnFocused", 'bool'), ("configFailOnPending", 'bool'), ("configFailOnEmptyDescription", 'bool'), ("configFailFast", 'bool'), ("configRandomize", 'bool'), ("configSeed", 'Maybe[int]'), ("configFailureReport", 'Maybe[str]'), ("configRerun", 'bool'), ("configRerunAllOnSuccess", 'bool'), ("configFilterPredicate", 'Maybe[_coconut.typing.Callable[[Path], bool]]'), ("configSkipPredicate", 'Maybe[_coconut.typing.Callable[[Path], bool]]'), ("configQuickCheckMaxSuccess", 'Maybe[int]'), ("configQuickCheckMaxDiscardRatio", 'Maybe[int]'), ("configQuickCheckMaxSize", 'Maybe[int]'), ("configQuickCheckMaxShrinks", 'Maybe[int]'), ("configColorMode", 'Maybe[bool]'), ("configUnicodeMode", 'Maybe[bool]'), ("configDiff", 'bool'), ("configDiffContext", 'Maybe[int]'), ("configTimes", 'bool'), ("configPrintCpuTime", 'bool'), ("configExpertMode", 'bool'), ("configFormatter", 'Maybe[Formatter]'), ("configConcurrentJobs", 'Maybe[int]')])):  #106 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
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
            _coconut_case_old_0 = _coconut.fields_of(Just)(old)[0]  #158 (line in Coconut source)
            return Just(lambda path: _coconut_case_old_0(path) or new(path))  #158 (line in Coconut source)
        return Just(new)  #159 (line in Coconut source)


else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('1 old, new', {"old": 'Maybe[_coconut.typing.Callable[[Path], bool]]', "new": '_coconut.typing.Callable[[Path], bool]', "return": 'Maybe[_coconut.typing.Callable[[Path], bool]]'})  #157 (line in Coconut source)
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



        if _coconut_match_check_0 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _either_of:', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)




def filterPredicate(pattern: str) -> (_coconut.typing.Callable[[Path], bool]):  #162 (line in Coconut source)
    """
    filterPredicate :: String -> Path -> Bool
    """  #165 (line in Coconut source)
    return lambda path: pattern in joinPath(path) or pattern in formatRequirement(path)  #166 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterPredicate)  #162 (line in Coconut source)


class _Option(_coconut.typing.NamedTuple("_Option", [("short", 'str'), ("name", 'str'), ("parse", '_coconut.typing.Callable[[str], T.Any]'), ("change", '_coconut.typing.Callable[[Config, T.Any], Config]'), ("description", 'str'), ("arg", '_coconut.typing.Optional[str]')])):  #172 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #172 (line in Coconut source)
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
            try: assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #436 (line in Coconut source)
            finally: pass  #436 (line in Coconut source)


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
            _coconut_match_check_1 = False  #482 (line in Coconut source)
            if TYPE_CHECKING:  #482 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_sentinel  #482 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #482 (line in Coconut source)
                _coconut_match_set_name_setting = _coconut_sentinel  #482 (line in Coconut source)
                config = _coconut_sentinel  #482 (line in Coconut source)
                name = _coconut_sentinel  #482 (line in Coconut source)
                setting = _coconut_sentinel  #482 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #482 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #482 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("config" not in _coconut_match_kwargs):  #482 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[0]  #482 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #482 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #482 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_7[0]  #482 (line in Coconut source)
                    _coconut_match_set_name_setting = _coconut_match_temp_7[1]  #482 (line in Coconut source)
                    if not _coconut_match_kwargs:  #482 (line in Coconut source)
                        _coconut_match_check_1 = True  #482 (line in Coconut source)
            if _coconut_match_check_1:  #482 (line in Coconut source)
                config = _coconut_match_set_name_config  #482 (line in Coconut source)
                name = _coconut_match_set_name_name  #482 (line in Coconut source)
                setting = _coconut_match_set_name_setting  #482 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #482 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (config, (name, setting)) => _set_option(name, config, setting)), from_files, _environment_options(env)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #482 (line in Coconut source)
            if _coconut_match_check_1 is False:  #482 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (config, (name, setting)) => _set_option(name, config, setting)), from_files, _environment_options(env)', _coconut_match_args, _coconut_match_kwargs)  #482 (line in Coconut source)
            return _coconut_tail_call_of(_set_option)(name, config, setting)  #483 (line in Coconut source)

    from_env = await _or_exit(  #482 (line in Coconut source)
        (asTypeOf)  #484 (line in Coconut source)
        (foldM(  #482 (line in Coconut source)
        (((lambda config, _coconut_lambda_arg_1: ([(_set_option(name, config, setting)) for [name, setting] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), from_files, _environment_options(env)),  #483 (line in Coconut source)
        Left("")))  #484 (line in Coconut source)
    return _or_exit(_parse_options(args, from_env))  #485 (line in Coconut source)


# Failure reports:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(readConfig)  #466 (line in Coconut source)


class _Report(_coconut.typing.NamedTuple("_Report", [("seed", 'int'), ("paths", 'T.List[Path]')])):  #491 (line in Coconut source)
    __slots__ = ()  #491 (line in Coconut source)
    _coconut_is_data = True  #491 (line in Coconut source)
    __match_args__ = ('seed', 'paths')  #491 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #491 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #491 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #491 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #491 (line in Coconut source)
    def __eq__(self, other):  #491 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #491 (line in Coconut source)
    def __hash__(self):  #491 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #491 (line in Coconut source)
    if not TYPE_CHECKING:  #491 (line in Coconut source)
        seed: int  #491 (line in Coconut source)
        paths: T.List[Path]  #491 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #491 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #491 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #491 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #491 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #491 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, paths,) = _coconut.data_field_getters(2)  #491 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #491 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed', 'paths'))  #491 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def _read_report(path: str) -> Maybe[_Report]:  #494 (line in Coconut source)
    if not _os.path.isfile(path):  #495 (line in Coconut source)
        return nothing  #496 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #497 (line in Coconut source)
        report = _json.load(file)  #498 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #499 (line in Coconut source)
        _Report(  #500 (line in Coconut source)
            report["seed"], [(tuple(groups), name) for groups, name in report["paths"]]))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_report)  #494 (line in Coconut source)


def _write_report(path: str, report: _Report) -> Unit:  #506 (line in Coconut source)
    with open(path, "w", encoding="utf-8") as file:  #507 (line in Coconut source)
        _json.dump({"seed": report.seed, "paths": report.paths}, file)  #508 (line in Coconut source)
    return ()  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_report)  #506 (line in Coconut source)


if TYPE_CHECKING:  #512 (line in Coconut source)
    @_coconut_tco  #512 (line in Coconut source)
    def _apply_report(report: Maybe[_Report], config: Config) -> Config:  #512 (line in Coconut source)
        """Only runs what failed the last time, with the same seed."""  #512 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        if _coconut.isinstance(report, Just) and _coconut.bool():  #515 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Just)(report)[0]  #515 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Report)  #515 (line in Coconut source)
            seed = _coconut_case_item_0.seed  #515 (line in Coconut source)
            paths = _coconut_case_item_0.paths  #515 (line in Coconut source)
            return config._replace(  #515 (line in Coconut source)
                configSeed=(alt)(config.configSeed, Just(seed)),  #516 (line in Coconut source)
                configFilterPredicate=(alt)(config.configFilterPredicate, (  #517 (line in Coconut source)
                    Just(lambda path: path in paths) if paths else nothing)))  #518 (line in Coconut source)
        return config  #521 (line in Coconut source)


# Running:


else:  #512 (line in Coconut source)
    @_coconut_tco  #512 (line in Coconut source)
    @_coconut_match_params('1 report, config', {"report": 'Maybe[_Report]', "config": 'Config', "return": 'Config'})  #513 (line in Coconut source)
    def _apply_report(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #512 (line in Coconut source)
        """Only runs what failed the last time, with the same seed."""  #512 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #512 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #512 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #512 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #512 (line in Coconut source)
        if not _coconut_match_check_2:  #515 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #515 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)):  #515 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #515 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just):  #515 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #515 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_temp_9  #515 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #515 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #515 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, _Report):  #515 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Report and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, _Report, '_Report', 2)  #515 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #515 (line in Coconut source)
                                _coconut_match_set_name_seed = _coconut_match_temp_12[0]  #515 (line in Coconut source)
                                _coconut_match_set_name_paths = _coconut_match_temp_12[1]  #515 (line in Coconut source)
                                if not _coconut_match_kwargs:  #515 (line in Coconut source)
                                    _coconut_match_check_2 = True  #515 (line in Coconut source)
            if _coconut_match_check_2:  #515 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #515 (line in Coconut source)
                paths = _coconut_match_set_name_paths  #515 (line in Coconut source)
                config = _coconut_match_set_name_config  #515 (line in Coconut source)

                return _coconut_tail_call_of(config._replace)(  #515 (line in Coconut source)
                    configSeed=(alt)(config.configSeed, Just(seed)),  #516 (line in Coconut source)
                    configFilterPredicate=(alt)(config.configFilterPredicate, (  #517 (line in Coconut source)
                        Just(lambda path: path in paths) if paths else nothing)))  #518 (line in Coconut source)

        if not _coconut_match_check_2:  #521 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #521 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #521 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_temp_13  #521 (line in Coconut source)
                if not _coconut_match_kwargs:  #521 (line in Coconut source)
                    _coconut_match_check_2 = True  #521 (line in Coconut source)
            if _coconut_match_check_2:  #521 (line in Coconut source)
                config = _coconut_match_set_name_config  #521 (line in Coconut source)

                return config  #521 (line in Coconut source)






        if _coconut_match_check_2 is False:  #512 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply_report:', _coconut_match_args, _coconut_match_kwargs)  #512 (line in Coconut source)




class _coconut_union__Step(_coconut.union_base):  #527 (line in Coconut source)
    """
    What happens while a spec runs, in order. An example's cleanups are those
    of the groups it's in, innermost first, each with whether it's the last
    example in there.
    """  #532 (line in Coconut source)
    __slots__ = ()  #527 (line in Coconut source)
    if TYPE_CHECKING:  #527 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_GroupStarted], _coconut.typing.Type[_GroupDone], _coconut.typing.Type[_Example]], ...]]'  #527 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Step]]'  #527 (line in Coconut source)
    else:  #527 (line in Coconut source)
        _coconut_union_variants = ('_GroupStarted', '_GroupDone', '_Example')  #527 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Step'))(_coconut_union__Step)  #527 (line in Coconut source)
class _GroupStarted(_coconut_union__Step, _coconut.typing.NamedTuple("_GroupStarted", [("path", 'Path')]), _coconut.union_variant):  #533 (line in Coconut source)
    __slots__ = ()  #533 (line in Coconut source)
    _coconut_is_data = True  #533 (line in Coconut source)
    __match_args__ = ('path',)  #533 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #533 (line in Coconut source)
    def __eq__(self, other):  #533 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #533 (line in Coconut source)
    def __hash__(self):  #533 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #533 (line in Coconut source)
    if not TYPE_CHECKING:  #533 (line in Coconut source)
        path: Path  #533 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #533 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #533 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #533 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #533 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #533 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #533 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #533 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #533 (line in Coconut source)
class _GroupDone(_coconut_union__Step, _coconut.typing.NamedTuple("_GroupDone", [("path", 'Path')]), _coconut.union_variant):  #534 (line in Coconut source)
    __slots__ = ()  #534 (line in Coconut source)
    _coconut_is_data = True  #534 (line in Coconut source)
    __match_args__ = ('path',)  #534 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #534 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #534 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #534 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #534 (line in Coconut source)
    def __eq__(self, other):  #534 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #534 (line in Coconut source)
    def __hash__(self):  #534 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #534 (line in Coconut source)
    if not TYPE_CHECKING:  #534 (line in Coconut source)
        path: Path  #534 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #534 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #534 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #534 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #534 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #534 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #534 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #534 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #534 (line in Coconut source)
class _Example(_coconut_union__Step, _coconut.typing.NamedTuple("_Example", [("path", 'Path'), ("item", 'Item'), ("cleanups", 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]')]), _coconut.union_variant):  #535 (line in Coconut source)
    __slots__ = ()  #535 (line in Coconut source)
    _coconut_is_data = True  #535 (line in Coconut source)
    __match_args__ = ('path', 'item', 'cleanups')  #535 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #535 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #535 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #535 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #535 (line in Coconut source)
    def __eq__(self, other):  #535 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #535 (line in Coconut source)
    def __hash__(self):  #535 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #535 (line in Coconut source)
    if not TYPE_CHECKING:  #535 (line in Coconut source)
        path: Path  #535 (line in Coconut source)
        item: Item  #535 (line in Coconut source)
        cleanups: T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]  #535 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #535 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #535 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #535 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #535 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #535 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, item, cleanups,) = _coconut.data_field_getters(3)  #535 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #535 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'item', 'cleanups'))  #535 (line in Coconut source)


if TYPE_CHECKING:  #527 (line in Coconut source)
    _Step = _GroupStarted | _GroupDone | _Example  #527 (line in Coconut source)
else:  #527 (line in Coconut source)
    _coconut_union__Step.__union_variants__ = (_GroupStarted, _GroupDone, _Example)  #527 (line in Coconut source)
    _coconut_union__Step.__union__ = _coconut_union__Step  #527 (line in Coconut source)
    _Step = _coconut_union__Step  #527 (line in Coconut source)

if TYPE_CHECKING:  #538 (line in Coconut source)
    _Cleanups = _coconut.TypeAliasType("_Cleanups", 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]')  # type: _coconut.typing.TypeAlias  #538 (line in Coconut source)
else:  #538 (line in Coconut source)
    _Cleanups = _coconut_type_alias('_Cleanups', 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]', _coconut.globals())  #538 (line in Coconut source)



if TYPE_CHECKING:  #541 (line in Coconut source)
    @_coconut_tco  #541 (line in Coconut source)
    def _steps(groups: T.Tuple[str, ...], cleanups: _Cleanups, tree: Tree) -> T.List[_Step]:  #541 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #541 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(Node, 2)[0] or Node) or _coconut.isinstance(tree, _coconut.unhandled_data_type(NodeWithCleanup, 2)[0] or NodeWithCleanup) or _coconut.isinstance(tree, _coconut.unhandled_data_type(Leaf, 1)[0] or Leaf):  #541 (line in Coconut source)
                pass  #541 (line in Coconut source)
            else:  #541 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #541 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #543 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #548 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #550 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #543 (line in Coconut source)
            name = _coconut.fields_of(Node)(tree)[0]  #543 (line in Coconut source)
            _coconut_case_children_0 = _coconut.fields_of(Node)(tree)[1]  #543 (line in Coconut source)
            return ([_GroupStarted((groups, name)),]  #544 (line in Coconut source)
                + _forest_steps(groups + (name,), cleanups, _coconut_case_children_0)  #545 (line in Coconut source)
                + [_GroupDone((groups, name)),])  #546 (line in Coconut source)
        if _coconut.isinstance(tree, NodeWithCleanup):  #548 (line in Coconut source)
            cleanup = _coconut.fields_of(NodeWithCleanup)(tree)[0]  #548 (line in Coconut source)
            _coconut_case_children_1 = _coconut.fields_of(NodeWithCleanup)(tree)[1]  #548 (line in Coconut source)
            return _forest_steps(groups, ((cleanup, True),) + cleanups, _coconut_case_children_1)  #549 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #550 (line in Coconut source)
            item = _coconut.fields_of(Leaf)(tree)[0]  #550 (line in Coconut source)
            return [_Example((groups, item.itemRequirement), item, cleanups),]  #551 (line in Coconut source)


        raise _coconut.NotImplementedError  #541 (line in Coconut source)
else:  #541 (line in Coconut source)
    @_coconut_tco  #541 (line in Coconut source)
    @_coconut_match_params('3 groups, cleanups, tree', {"groups": 'T.Tuple[str, ...]', "cleanups": '_Cleanups', "tree": 'Tree', "return": 'T.List[_Step]'})  #542 (line in Coconut source)
    def _steps(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #541 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #541 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #541 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #541 (line in Coconut source)
        if not _coconut_match_check_3:  #543 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #543 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #543 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #543 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #543 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Node):  #543 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Node, 'Node', 2)  # type: _coconut_matched_fields  #543 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #543 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #543 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_15[1]  #543 (line in Coconut source)
                        if not _coconut_match_kwargs:  #543 (line in Coconut source)
                            _coconut_match_check_3 = True  #543 (line in Coconut source)
            if _coconut_match_check_3:  #543 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #543 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #543 (line in Coconut source)
                name = _coconut_match_set_name_name  #543 (line in Coconut source)
                children = _coconut_match_set_name_children  #543 (line in Coconut source)

                return ([_GroupStarted((groups, name)),]  #544 (line in Coconut source)
                    + _forest_steps(groups + (name,), cleanups, children)  #545 (line in Coconut source)
                    + [_GroupDone((groups, name)),])  #546 (line in Coconut source)

        if not _coconut_match_check_3:  #548 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #548 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #548 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #548 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #548 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NodeWithCleanup):  #548 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #548 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #548 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_17[0]  #548 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_17[1]  #548 (line in Coconut source)
                        if not _coconut_match_kwargs:  #548 (line in Coconut source)
                            _coconut_match_check_3 = True  #548 (line in Coconut source)
            if _coconut_match_check_3:  #548 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #548 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #548 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #548 (line in Coconut source)
                children = _coconut_match_set_name_children  #548 (line in Coconut source)

                return _coconut_tail_call_of(_forest_steps)(groups, ((cleanup, True),) + cleanups, children)  #549 (line in Coconut source)

        if not _coconut_match_check_3:  #550 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #550 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #550 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #550 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #550 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Leaf):  #550 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #550 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #550 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_19[0]  #550 (line in Coconut source)
                        if not _coconut_match_kwargs:  #550 (line in Coconut source)
                            _coconut_match_check_3 = True  #550 (line in Coconut source)
            if _coconut_match_check_3:  #550 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #550 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #550 (line in Coconut source)
                item = _coconut_match_set_name_item  #550 (line in Coconut source)

                return [_Example((groups, item.itemRequirement), item, cleanups),]  #551 (line in Coconut source)



        if _coconut_match_check_3 is False:  #541 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _steps:', _coconut_match_args, _coconut_match_kwargs)  #541 (line in Coconut source)




def _forest_steps(  #555 (line in Coconut source)
    groups: T.Tuple[str, ...],  #556 (line in Coconut source)
    cleanups: _Cleanups,  #557 (line in Coconut source)
    forest: Forest  #558 (line in Coconut source)
    ) -> T.List[_Step]:  #559 (line in Coconut source)
    _coconut_where_not_last_0 = tuple(((cleanup, False) for cleanup, _ in cleanups))  #564 (line in Coconut source)


    return [  #560 (line in Coconut source)
        step for i, tree in enumerate(forest)  #561 (line in Coconut source)
        for step in _steps(groups, cleanups if i == len(forest) - 1 else _coconut_where_not_last_0, tree)]  #562 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forest_steps)  #555 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def _with_result(func: _coconut.typing.Callable[[ResultStatus], ResultStatus], item: Item) -> Item:  #567 (line in Coconut source)
    """item, but with a different result."""  #568 (line in Coconut source)
    return _coconut_tail_call_of(item._replace)(itemExample=lambda params, hook:  #569 (line in Coconut source)
        ((fmap)(lambda result: Result(result.resultInfo, func(result.resultStatus)),  #571 (line in Coconut source)
        item.itemExample(params, hook))))  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_result)  #567 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def _fail_with(reason: str, status: ResultStatus) -> ResultStatus:  #575 (line in Coconut source)
    if (isinstance)(status, Failure):  #576 (line in Coconut source)
        return status  #576 (line in Coconut source)
    return _coconut_tail_call_of(Failure)(nothing, Reason(reason))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_with)  #575 (line in Coconut source)


if TYPE_CHECKING:  #579 (line in Coconut source)
    @_coconut_tco  #579 (line in Coconut source)
    def _fail_pending(status: ResultStatus) -> ResultStatus:  #579 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #581 (line in Coconut source)
        if _coconut.isinstance(status, Pending):  #581 (line in Coconut source)
            location = _coconut.fields_of(Pending)(status)[0]  #581 (line in Coconut source)
            return Failure(  #581 (line in Coconut source)
                location, Reason("item is pending; failing due to --fail-on=pending"))  #582 (line in Coconut source)
        return status  #584 (line in Coconut source)


else:  #579 (line in Coconut source)
    @_coconut_tco  #579 (line in Coconut source)
    @_coconut_match_params('0 status', {"status": 'ResultStatus', "return": 'ResultStatus'})  #580 (line in Coconut source)
    def _fail_pending(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #579 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #579 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #579 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #579 (line in Coconut source)
        if not _coconut_match_check_4:  #581 (line in Coconut source)
            if _coconut_match_args_len == 1:  #581 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #581 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Pending):  #581 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #581 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #581 (line in Coconut source)
                        _coconut_match_set_name_location = _coconut_match_temp_21[0]  #581 (line in Coconut source)
                        if not _coconut_match_kwargs:  #581 (line in Coconut source)
                            _coconut_match_check_4 = True  #581 (line in Coconut source)
            if _coconut_match_check_4:  #581 (line in Coconut source)
                location = _coconut_match_set_name_location  #581 (line in Coconut source)

                return _coconut_tail_call_of(Failure)(  #581 (line in Coconut source)
                    location, Reason("item is pending; failing due to --fail-on=pending"))  #582 (line in Coconut source)

        if not _coconut_match_check_4:  #584 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)):  #584 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #584 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_22  #584 (line in Coconut source)
                if not _coconut_match_kwargs:  #584 (line in Coconut source)
                    _coconut_match_check_4 = True  #584 (line in Coconut source)
            if _coconut_match_check_4:  #584 (line in Coconut source)
                status = _coconut_match_set_name_status  #584 (line in Coconut source)

                return status  #584 (line in Coconut source)



        if _coconut_match_check_4 is False:  #579 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fail_pending:', _coconut_match_args, _coconut_match_kwargs)  #579 (line in Coconut source)




@_coconut_tco  #587 (line in Coconut source)
def _prepare_item(config: Config, item: Item) -> Item:  #587 (line in Coconut source)
    """item, as the options that make things fail say, and with a description."""  #588 (line in Coconut source)
    problems = [(  #589 (line in Coconut source)
            config.configFailOnEmptyDescription and not item.itemRequirement,  #591 (line in Coconut source)
            _coconut_partial(_fail_with,  #592 (line in Coconut source)
                "item has no description; failing due to --fail-on=empty-description")), (  #593 (line in Coconut source)
            config.configFailOnFocused and item.itemIsFocused,  #597 (line in Coconut source)
            _coconut_partial(_fail_with, "item is focused; failing due to --fail-on=focused")),  #598 (line in Coconut source)
        (config.configFailOnPending, _fail_pending)]  #600 (line in Coconut source)
    named = item._replace(  #602 (line in Coconut source)
        itemRequirement=item.itemRequirement or "(unspecified behavior)")  #603 (line in Coconut source)
    checked = reduce(  #605 (line in Coconut source)
        lambda x, func: _with_result(func, x),  #606 (line in Coconut source)
        [func for applies, func in problems if applies],  #607 (line in Coconut source)
        named)  #608 (line in Coconut source)
    if config.configDryRun:  #612 (line in Coconut source)
        return _coconut_tail_call_of(checked._replace)(itemExample=const(IO.__pure__(Result("", Success()))))  #611 (line in Coconut source)
    return checked  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepare_item)  #587 (line in Coconut source)


def _selected(config: Config, path: Path, item: Item) -> bool:  #617 (line in Coconut source)
    """Whether to run item."""  #618 (line in Coconut source)
    return item.itemIsFocused and all((pred(path) for pred in config.configFilterPredicate)) and not any(  #619 (line in Coconut source)
        (pred(path) for pred in config.configSkipPredicate))  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selected)  #617 (line in Coconut source)


if TYPE_CHECKING:  #624 (line in Coconut source)
    @_coconut_tco  #624 (line in Coconut source)
    def _shuffle_tree(rng: _random.Random, tree: Tree) -> Tree:  #624 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #626 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #627 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #626 (line in Coconut source)
            name = _coconut.fields_of(Node)(tree)[0]  #626 (line in Coconut source)
            _coconut_case_children_2 = _coconut.fields_of(Node)(tree)[1]  #626 (line in Coconut source)
            return Node(name, _shuffle(rng, _coconut_case_children_2))  #626 (line in Coconut source)
        if _coconut.isinstance(tree, NodeWithCleanup):  #627 (line in Coconut source)
            cleanup = _coconut.fields_of(NodeWithCleanup)(tree)[0]  #627 (line in Coconut source)
            _coconut_case_children_3 = _coconut.fields_of(NodeWithCleanup)(tree)[1]  #627 (line in Coconut source)
            return NodeWithCleanup(  #627 (line in Coconut source)
                cleanup, _shuffle(rng, _coconut_case_children_3))  #628 (line in Coconut source)
        leaf = tree  #630 (line in Coconut source)
        return leaf  #630 (line in Coconut source)


else:  #624 (line in Coconut source)
    @_coconut_tco  #624 (line in Coconut source)
    @_coconut_match_params('2 rng, tree', {"rng": '_random.Random', "tree": 'Tree', "return": 'Tree'})  #625 (line in Coconut source)
    def _shuffle_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #624 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #624 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #624 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #624 (line in Coconut source)
        if not _coconut_match_check_5:  #626 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rng" not in _coconut_match_kwargs):  #626 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_args[0]  #626 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #626 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Node):  #626 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Node, 'Node', 2)  # type: _coconut_matched_fields  #626 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #626 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #626 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_24[1]  #626 (line in Coconut source)
                        if not _coconut_match_kwargs:  #626 (line in Coconut source)
                            _coconut_match_check_5 = True  #626 (line in Coconut source)
            if _coconut_match_check_5:  #626 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #626 (line in Coconut source)
                name = _coconut_match_set_name_name  #626 (line in Coconut source)
                children = _coconut_match_set_name_children  #626 (line in Coconut source)

                return _coconut_tail_call_of(Node)(name, _shuffle(rng, children))  #626 (line in Coconut source)

        if not _coconut_match_check_5:  #627 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rng" not in _coconut_match_kwargs):  #627 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_args[0]  #627 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #627 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, NodeWithCleanup):  #627 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #627 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #627 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_26[0]  #627 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_26[1]  #627 (line in Coconut source)
                        if not _coconut_match_kwargs:  #627 (line in Coconut source)
                            _coconut_match_check_5 = True  #627 (line in Coconut source)
            if _coconut_match_check_5:  #627 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #627 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #627 (line in Coconut source)
                children = _coconut_match_set_name_children  #627 (line in Coconut source)

                return _coconut_tail_call_of(NodeWithCleanup)(  #627 (line in Coconut source)
                    cleanup, _shuffle(rng, children))  #628 (line in Coconut source)

        if not _coconut_match_check_5:  #630 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)):  #630 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #630 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_match_temp_27  #630 (line in Coconut source)
                if not _coconut_match_kwargs:  #630 (line in Coconut source)
                    _coconut_match_check_5 = True  #630 (line in Coconut source)
            if _coconut_match_check_5:  #630 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #630 (line in Coconut source)

                return leaf  #630 (line in Coconut source)



        if _coconut_match_check_5 is False:  #624 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shuffle_tree:', _coconut_match_args, _coconut_match_kwargs)  #624 (line in Coconut source)




def _shuffle(rng: _random.Random, forest: Forest) -> Forest:  #633 (line in Coconut source)
    return tuple((_shuffle_tree(rng, tree) for tree in rng.sample(forest, len(forest))))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shuffle)  #633 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def _prepare(config: Config, seed: int, forest: Forest) -> Forest:  #637 (line in Coconut source)
    """The examples to run, in order."""  #638 (line in Coconut source)
    _coconut_where_prepared_0 = tuple((_map_items(_coconut_partial(_prepare_item, config), tree) for tree in forest))  #640 (line in Coconut source)
    _coconut_where_focused_0 = _coconut_where_prepared_0 if config.configFocusedOnly else _focus_forest(_coconut_where_prepared_0)  #641 (line in Coconut source)
    _coconut_where_selected_0 = _filter_forest(_coconut_partial(_selected, config), (), _coconut_where_focused_0)  #642 (line in Coconut source)


    if config.configRandomize:  #639 (line in Coconut source)
        return _coconut_tail_call_of(_shuffle)(_random.Random(seed), _coconut_where_selected_0)  #639 (line in Coconut source)
    return _coconut_where_selected_0  #639 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepare)  #637 (line in Coconut source)


@do  #645 (line in Coconut source)
async def _timed(action: IO[Result]) -> IO[(_coconut.typing.Tuple[float, Result])]:  #646 (line in Coconut source)
    start = await IO(_time.monotonic)  #647 (line in Coconut source)
    result = await safeEvaluate(action)  #648 (line in Coconut source)
    end = await IO(_time.monotonic)  #649 (line in Coconut source)
    return pure((end - start, result))  #650 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #645 (line in Coconut source)


if TYPE_CHECKING:  #653 (line in Coconut source)
    _Timed = _coconut.TypeAliasType("_Timed", '(_coconut.typing.Tuple[float, Result])')  # type: _coconut.typing.TypeAlias  #653 (line in Coconut source)
else:  #653 (line in Coconut source)
    _Timed = _coconut_type_alias('_Timed', '(_coconut.typing.Tuple[float, Result])', _coconut.globals())  #653 (line in Coconut source)



@_coconut_tco  #656 (line in Coconut source)
def _start_job(sem: QSem, params: Params, step: _Example) -> IO[Async[_Timed]]:  #656 (line in Coconut source)
    return _coconut_tail_call_of(async_)(  #657 (line in Coconut source)
        bracket_(  #658 (line in Coconut source)
            waitQSem(sem),  #659 (line in Coconut source)
            signalQSem(sem),  #660 (line in Coconut source)
            _timed(step.item.itemExample(params, _no_hook))))  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_job)  #656 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def _no_hook(run: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[T.Any]:  #666 (line in Coconut source)
    return _coconut_tail_call_of(run)(())  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_hook)  #666 (line in Coconut source)


if TYPE_CHECKING:  #669 (line in Coconut source)
    @_coconut_tco  #669 (line in Coconut source)
    def _merged(result: Result, cleanup: ResultStatus) -> Result:  #669 (line in Coconut source)
        """A result, after a cleanup's."""  #669 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #669 (line in Coconut source)
            if _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Success, 0)[0] or Success) or _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Pending, 2)[0] or Pending) and _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Failure, 2)[0] or Failure):  #669 (line in Coconut source)
                pass  #669 (line in Coconut source)
            elif _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Pending, 2)[0] or Pending):  #669 (line in Coconut source)
                _coconut.match_unhandled(cleanup)  #669 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #669 (line in Coconut source)
                    pass  #669 (line in Coconut source)
                else:  #669 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #669 (line in Coconut source)
            elif _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Failure, 2)[0] or Failure):  #669 (line in Coconut source)
                _coconut.match_unhandled(cleanup)  #669 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Failure)(cleanup)[1]  #669 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #669 (line in Coconut source)
                    pass  #669 (line in Coconut source)
                else:  #669 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #669 (line in Coconut source)
            else:  #669 (line in Coconut source)
                _coconut.match_unhandled(cleanup)  #669 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #669 (line in Coconut source)
                    pass  #669 (line in Coconut source)
                else:  #669 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #669 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Success, 'Success', 0)  # type: _coconut_matched_fields  #672 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #673 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #673 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #674 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #674 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #675 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #675 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Error, 'Error', 2)  # type: _coconut_matched_fields  #675 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Success, _coconut.typing.cast(Success, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #672 (line in Coconut source)
        if _coconut.is_instance(cleanup, _coconut_case_instance_0):  #672 (line in Coconut source)
            return result  #672 (line in Coconut source)
        if _coconut.isinstance(result, Result) and _coconut.bool():  #673 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Result)(result)[1]  #673 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Failure)  #673 (line in Coconut source)
            _coconut_case_result_0 = result  #673 (line in Coconut source)
            return _coconut_case_result_0  #673 (line in Coconut source)
        _coconut_case_item_2 = result  #674 (line in Coconut source)
        if _coconut.isinstance(cleanup, Pending) and _coconut.bool():  #674 (line in Coconut source)
            _coconut_case_result_1 = _coconut_sentinel  #674 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Result)  #674 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Result)(_coconut_case_item_2)[1]  #674 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Pending)  #674 (line in Coconut source)
            return _coconut_case_result_1  #674 (line in Coconut source)
        if _coconut.isinstance(result, Result) and _coconut.isinstance(cleanup, Failure) and _coconut.bool():  #675 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(Failure)(cleanup)[1]  #675 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Error)  #675 (line in Coconut source)
            _coconut_case_info_0 = _coconut.fields_of(Result)(result)[0]  #675 (line in Coconut source)
            location = _coconut.fields_of(Failure)(cleanup)[0]  #675 (line in Coconut source)
            preface = _coconut.fields_of(Error)(_coconut_case_item_4)[0]  #675 (line in Coconut source)
            exc = _coconut.fields_of(Error)(_coconut_case_item_4)[1]  #675 (line in Coconut source)
            return Result(  #676 (line in Coconut source)
                _coconut_case_info_0, Failure(location, Error((alt)(preface, Just("in afterAll-hook:")), exc)))  #677 (line in Coconut source)
        if _coconut.isinstance(result, Result):  #679 (line in Coconut source)
            _coconut_case_info_1 = _coconut.fields_of(Result)(result)[0]  #679 (line in Coconut source)
            status = cleanup  #679 (line in Coconut source)
            return Result(_coconut_case_info_1, status)  #679 (line in Coconut source)


        raise _coconut.NotImplementedError  #669 (line in Coconut source)
else:  #669 (line in Coconut source)
    @_coconut_tco  #669 (line in Coconut source)
    @_coconut_match_params('2 result, cleanup', {"result": 'Result', "cleanup": 'ResultStatus', "return": 'Result'})  #670 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #669 (line in Coconut source)
        """A result, after a cleanup's."""  #669 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #669 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #669 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #669 (line in Coconut source)
        if not _coconut_match_check_6:  #672 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #672 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[0]  #672 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #672 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Success):  #672 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Success, 'Success', 0)  # type: _coconut_matched_fields  #672 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #672 (line in Coconut source)
                        if not _coconut_match_kwargs:  #672 (line in Coconut source)
                            _coconut_match_check_6 = True  #672 (line in Coconut source)
            if _coconut_match_check_6:  #672 (line in Coconut source)
                result = _coconut_match_set_name_result  #672 (line in Coconut source)

                return result  #672 (line in Coconut source)

        if not _coconut_match_check_6:  #673 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #673 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[0]  #673 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #673 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Result):  #673 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Result, 'Result', 2)  # type: _coconut_matched_fields  #673 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #673 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31[1]  #673 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_32, Failure):  #673 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #673 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #673 (line in Coconut source)
                                if not _coconut_match_kwargs:  #673 (line in Coconut source)
                                    _coconut_match_check_6 = True  #673 (line in Coconut source)
            if _coconut_match_check_6:  #673 (line in Coconut source)
                result = _coconut_match_set_name_result  #673 (line in Coconut source)

                return result  #673 (line in Coconut source)

        if not _coconut_match_check_6:  #674 (line in Coconut source)
            if not TYPE_CHECKING:  #674 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Result)) if _coconut_match_args_len == 2 else False  #674 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #674 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #674 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[0]  #674 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #674 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #674 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_34, Result)) and (_coconut.isinstance(_coconut_match_temp_35, Pending)):  #674 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Result, 'Result', 2)  # type: _coconut_matched_fields  #674 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #674 (line in Coconut source)
                        if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_37 is not None):  #674 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_36[1]  #674 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_38, Pending):  #674 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #674 (line in Coconut source)
                                if _coconut_match_temp_39 is not None:  #674 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #674 (line in Coconut source)
                                        _coconut_match_check_6 = True  #674 (line in Coconut source)
                if _coconut_match_check_6:  #674 (line in Coconut source)
                    result = _coconut_match_set_name_result  #674 (line in Coconut source)

                    return result  #674 (line in Coconut source)

        if not _coconut_match_check_6:  #675 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #675 (line in Coconut source)
                if _coconut_match_args_len == 2:  #675 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #675 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1]  #675 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_40, Result)) and (_coconut.isinstance(_coconut_match_temp_41, Failure)):  #675 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Result, 'Result', 2)  # type: _coconut_matched_fields  #675 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #675 (line in Coconut source)
                        if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #675 (line in Coconut source)
                            _coconut_match_set_name_info = _coconut_match_temp_42[0]  #675 (line in Coconut source)
                            _coconut_match_set_name_location = _coconut_match_temp_43[0]  #675 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43[1]  #675 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_44, Error):  #675 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Error, 'Error', 2)  # type: _coconut_matched_fields  #675 (line in Coconut source)
                                if _coconut_match_temp_45 is not None:  #675 (line in Coconut source)
                                    _coconut_match_set_name_preface = _coconut_match_temp_45[0]  #675 (line in Coconut source)
                                    _coconut_match_set_name_exc = _coconut_match_temp_45[1]  #675 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #675 (line in Coconut source)
                                        _coconut_match_check_6 = True  #675 (line in Coconut source)
                if _coconut_match_check_6:  #675 (line in Coconut source)
                    info = _coconut_match_set_name_info  #675 (line in Coconut source)
                    location = _coconut_match_set_name_location  #675 (line in Coconut source)
                    preface = _coconut_match_set_name_preface  #675 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #675 (line in Coconut source)

                    return _coconut_tail_call_of(Result)(  #676 (line in Coconut source)
                        info, Failure(location, Error((alt)(preface, Just("in afterAll-hook:")), exc)))  #677 (line in Coconut source)

        if not _coconut_match_check_6:  #679 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #679 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #679 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #679 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Result):  #679 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Result, 'Result', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_47  #679 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #679 (line in Coconut source)
                        _coconut_match_set_name_info = _coconut_match_temp_48[0]  #679 (line in Coconut source)
                        if not _coconut_match_kwargs:  #679 (line in Coconut source)
                            _coconut_match_check_6 = True  #679 (line in Coconut source)
            if _coconut_match_check_6:  #679 (line in Coconut source)
                info = _coconut_match_set_name_info  #679 (line in Coconut source)
                status = _coconut_match_set_name_status  #679 (line in Coconut source)

                return _coconut_tail_call_of(Result)(info, status)  #679 (line in Coconut source)



        if _coconut_match_check_6 is False:  #669 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merged:', _coconut_match_args, _coconut_match_kwargs)  #669 (line in Coconut source)




@do  #682 (line in Coconut source)
async def _clean_up(fail_fast: bool, timed: _Timed, cleanup: (_coconut.typing.Tuple[IO[T.Any], bool])) -> IO[_Timed]:  #683 (line in Coconut source)
    """Runs a cleanup after an example, if it's the last one to run in the group."""  #684 (line in Coconut source)
    action, is_last = cleanup  #685 (line in Coconut source)
    seconds, result = timed  #686 (line in Coconut source)
    if not is_last and not (fail_fast and (isinstance)(result.resultStatus, Failure)):  #687 (line in Coconut source)
        return pure(timed)  #688 (line in Coconut source)
    more_seconds, cleaned = await _timed((fmap)(const(Result("", Success())), action))  #689 (line in Coconut source)
    return pure((seconds + more_seconds, _merged(result, cleaned.resultStatus)))  #690 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean_up)  #682 (line in Coconut source)


if TYPE_CHECKING:  #693 (line in Coconut source)
    @_coconut_tco  #693 (line in Coconut source)
    def _located(item: Item, status: ResultStatus) -> ResultStatus:  #693 (line in Coconut source)
        """A failure that doesn't know where it is happened where the example is."""  #693 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #696 (line in Coconut source)
        if _coconut.isinstance(status, Failure):  #696 (line in Coconut source)
            location = _coconut.fields_of(Failure)(status)[0]  #696 (line in Coconut source)
            reason = _coconut.fields_of(Failure)(status)[1]  #696 (line in Coconut source)
            return Failure(  #696 (line in Coconut source)
                (alt)  #697 (line in Coconut source)
                (  #696 (line in Coconut source)
                location, item.itemLocation), reason)  #697 (line in Coconut source)
        return status  #699 (line in Coconut source)


else:  #693 (line in Coconut source)
    @_coconut_tco  #693 (line in Coconut source)
    @_coconut_match_params('0 item, status', {"item": 'Item', "status": 'ResultStatus', "return": 'ResultStatus'})  #694 (line in Coconut source)
    def _located(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #693 (line in Coconut source)
        """A failure that doesn't know where it is happened where the example is."""  #693 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #693 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #693 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #693 (line in Coconut source)
        if not _coconut_match_check_7:  #696 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("item" not in _coconut_match_kwargs):  #696 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[0]  #696 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #696 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Failure):  #696 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #696 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #696 (line in Coconut source)
                        _coconut_match_set_name_location = _coconut_match_temp_50[0]  #696 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_50[1]  #696 (line in Coconut source)
                        if not _coconut_match_kwargs:  #696 (line in Coconut source)
                            _coconut_match_check_7 = True  #696 (line in Coconut source)
            if _coconut_match_check_7:  #696 (line in Coconut source)
                item = _coconut_match_set_name_item  #696 (line in Coconut source)
                location = _coconut_match_set_name_location  #696 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #696 (line in Coconut source)

                return _coconut_tail_call_of(Failure)(  #696 (line in Coconut source)
                    (alt)  #697 (line in Coconut source)
                    (  #696 (line in Coconut source)
                    location, item.itemLocation), reason)  #697 (line in Coconut source)

        if not _coconut_match_check_7:  #699 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #699 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #699 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_51  #699 (line in Coconut source)
                if not _coconut_match_kwargs:  #699 (line in Coconut source)
                    _coconut_match_check_7 = True  #699 (line in Coconut source)
            if _coconut_match_check_7:  #699 (line in Coconut source)
                status = _coconut_match_set_name_status  #699 (line in Coconut source)

                return status  #699 (line in Coconut source)



        if _coconut_match_check_7 is False:  #693 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _located:', _coconut_match_args, _coconut_match_kwargs)  #693 (line in Coconut source)




@_coconut_tco  #702 (line in Coconut source)
def _params(config: Config, seed: int) -> Params:  #702 (line in Coconut source)
    """How to run properties."""  #703 (line in Coconut source)
    return _coconut_tail_call_of(Params)(stdArgs._replace(seed=seed, **{name: n for name, option in [  #704 (line in Coconut source)
        ("maxSuccess", config.configQuickCheckMaxSuccess),  #705 (line in Coconut source)
        ("maxDiscardRatio", config.configQuickCheckMaxDiscardRatio),  #706 (line in Coconut source)
        ("maxSize", config.configQuickCheckMaxSize),  #707 (line in Coconut source)
        ("maxShrinks", config.configQuickCheckMaxShrinks)  #708 (line in Coconut source)
        ] for n in option}))  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params)  #702 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def _format_config(  #712 (line in Coconut source)
    config: Config,  #713 (line in Coconut source)
    seed: int,  #714 (line in Coconut source)
    total: int,  #715 (line in Coconut source)
    results: T.Any  #716 (line in Coconut source)
    ) -> FormatConfig:  #717 (line in Coconut source)
    """What the formatter gets, which depends on what the terminal can do."""  #718 (line in Coconut source)
    env = _os.environ  #719 (line in Coconut source)
    github = env.get("GITHUB_ACTIONS") == "true"  #720 (line in Coconut source)
    terminal = _sys.stdout.isatty()  #721 (line in Coconut source)
    color = next(  #722 (line in Coconut source)
        iter(config.configColorMode), github or (terminal and "NO_COLOR" not in env))  #723 (line in Coconut source)
    encoding = (getattr(_sys.stdout, "encoding", None) or "").lower()  #725 (line in Coconut source)
    return _coconut_tail_call_of(FormatConfig)(  #726 (line in Coconut source)
        write=_write,  #727 (line in Coconut source)
        results=results,  #728 (line in Coconut source)
        startTime=_time.monotonic(),  #729 (line in Coconut source)
        startCPUTime=_time.process_time(),  #730 (line in Coconut source)
        useColor=color,  #731 (line in Coconut source)
        reportProgress=color and terminal and not github,  #732 (line in Coconut source)
        outputUnicode=next(iter(config.configUnicodeMode), encoding.startswith("utf")),  #733 (line in Coconut source)
        useDiff=config.configDiff,  #734 (line in Coconut source)
        diffContext=config.configDiffContext,  #735 (line in Coconut source)
        printTimes=config.configTimes,  #736 (line in Coconut source)
        printCpuTime=config.configPrintCpuTime,  #737 (line in Coconut source)
        usedSeed=seed,  #738 (line in Coconut source)
        expectedTotalCount=total,  #739 (line in Coconut source)
        expertMode=config.configExpertMode)  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_config)  #712 (line in Coconut source)


def _write(text: str) -> Unit:  #744 (line in Coconut source)
    _sys.stdout.write(text)  #745 (line in Coconut source)
    _sys.stdout.flush()  #746 (line in Coconut source)
    return ()  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #744 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("formatter", 'Formatter'), ("format_config", 'FormatConfig'), ("params", 'Params'), ("fail_fast", 'bool'), ("jobs", 'T.Mapping[int, Async[_Timed]]')])):  #750 (line in Coconut source)
    """A run of a spec, with the examples that are already running, by their steps' numbers."""  #757 (line in Coconut source)

    __slots__ = ()  #750 (line in Coconut source)
    _coconut_is_data = True  #750 (line in Coconut source)
    __match_args__ = ('formatter', 'format_config', 'params', 'fail_fast', 'jobs')  #750 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #750 (line in Coconut source)
    def __eq__(self, other):  #750 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #750 (line in Coconut source)
    def __hash__(self):  #750 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #750 (line in Coconut source)
    if not TYPE_CHECKING:  #750 (line in Coconut source)
        formatter: Formatter  #750 (line in Coconut source)
        format_config: FormatConfig  #750 (line in Coconut source)
        params: Params  #750 (line in Coconut source)
        fail_fast: bool  #750 (line in Coconut source)
        jobs: T.Mapping[int, Async[_Timed]]  #750 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #750 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #750 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #750 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #750 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #750 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter, format_config, params, fail_fast, jobs,) = _coconut.data_field_getters(5)  #750 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #750 (line in Coconut source)

    @_coconut_tco  #759 (line in Coconut source)
    def format(self, action: _F.FormatM[T.Any]) -> IO[T.Any]:  #759 (line in Coconut source)
        return _coconut_tail_call_of(action.runFormatM)(  #759 (line in Coconut source)
            self.format_config)  #760 (line in Coconut source)


    if TYPE_CHECKING:  #763 (line in Coconut source)
        @_coconut_tco  #763 (line in Coconut source)
        def step(self, i: int, step: _Step) -> IO[bool]:  #763 (line in Coconut source)
            """Does a step, and says whether to stop after it."""  #763 (line in Coconut source)

            if _coconut.isinstance(step, _GroupStarted):  #766 (line in Coconut source)
                _coconut_case_path_0 = step.path  #767 (line in Coconut source)
                return ((seqM)(self.format(self.formatter.formatterGroupStarted(_coconut_case_path_0)), pure(False)))  #767 (line in Coconut source)
            if _coconut.isinstance(step, _GroupDone):  #769 (line in Coconut source)
                _coconut_case_path_1 = step.path  #770 (line in Coconut source)
                return ((seqM)(self.format(self.formatter.formatterGroupDone(_coconut_case_path_1)), pure(False)))  #770 (line in Coconut source)
            example = step  #772 (line in Coconut source)
            return self.example(i, example)  #772 (line in Coconut source)

    else:  #763 (line in Coconut source)
        @_coconut_tco  #763 (line in Coconut source)
        @_coconut_match_params('3 self, i, step', {"i": 'int', "step": '_Step', "return": 'IO[bool]'}, classdict=_coconut.locals())  #764 (line in Coconut source)
        def step(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #763 (line in Coconut source)
            """Does a step, and says whether to stop after it."""  #763 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #763 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #763 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #763 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #763 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #763 (line in Coconut source)
            if not _coconut_match_check_8:  #766 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("self" not in _coconut_match_kwargs):  #766 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #766 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[2]  #766 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, _GroupStarted):  #766 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is _GroupStarted and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, _GroupStarted, '_GroupStarted', 1)  #766 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #766 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_53[0]  #766 (line in Coconut source)
                            if not _coconut_match_kwargs:  #766 (line in Coconut source)
                                _coconut_match_check_8 = True  #766 (line in Coconut source)
                if _coconut_match_check_8:  #766 (line in Coconut source)
                    self = _coconut_match_set_name_self  #766 (line in Coconut source)
                    path = _coconut_match_set_name_path  #766 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(self.format(self.formatter.formatterGroupStarted(path)), pure(False))  #767 (line in Coconut source)

            if not _coconut_match_check_8:  #769 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("self" not in _coconut_match_kwargs):  #769 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #769 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[2]  #769 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, _GroupDone):  #769 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is _GroupDone and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, _GroupDone, '_GroupDone', 1)  #769 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #769 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_55[0]  #769 (line in Coconut source)
                            if not _coconut_match_kwargs:  #769 (line in Coconut source)
                                _coconut_match_check_8 = True  #769 (line in Coconut source)
                if _coconut_match_check_8:  #769 (line in Coconut source)
                    self = _coconut_match_set_name_self  #769 (line in Coconut source)
                    path = _coconut_match_set_name_path  #769 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(self.format(self.formatter.formatterGroupDone(path)), pure(False))  #770 (line in Coconut source)

            if not _coconut_match_check_8:  #772 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #772 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #772 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #772 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #772 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_56  #772 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_57  #772 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_58  #772 (line in Coconut source)
                    if not _coconut_match_kwargs:  #772 (line in Coconut source)
                        _coconut_match_check_8 = True  #772 (line in Coconut source)
                if _coconut_match_check_8:  #772 (line in Coconut source)
                    self = _coconut_match_set_name_self  #772 (line in Coconut source)
                    i = _coconut_match_set_name_i  #772 (line in Coconut source)
                    example = _coconut_match_set_name_example  #772 (line in Coconut source)

                    return _coconut_tail_call_of(self.example)(i, example)  #772 (line in Coconut source)


            if _coconut_match_check_8 is False:  #763 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def step:', _coconut_match_args, _coconut_match_kwargs)  #763 (line in Coconut source)




    @do  #774 (line in Coconut source)
    async def example(self, i: int, step: T.Any) -> IO[bool]:  #775 (line in Coconut source)
        path, item, cleanups = step  #776 (line in Coconut source)
        await self.format(self.formatter.formatterItemStarted(path))  #777 (line in Coconut source)
        ran: _Timed = await (  #778 (line in Coconut source)
            wait(self.jobs[i])  #779 (line in Coconut source)
            if i in self.jobs  #780 (line in Coconut source)
            else _timed(item.itemExample(self.params, _no_hook)))  #781 (line in Coconut source)
        seconds, result = await foldM(_coconut_partial(_clean_up, self.fail_fast), ran, cleanups)  #783 (line in Coconut source)
        done = _F.Item(  #784 (line in Coconut source)
            item.itemLocation,  #785 (line in Coconut source)
            seconds,  #786 (line in Coconut source)
            result.resultInfo,  #787 (line in Coconut source)
            _located(item, result.resultStatus))  #788 (line in Coconut source)
        await modifyIORef(self.format_config.results, (_coconut_complex_partial(_coconut.operator.add, {1: ((path, done),)}, 2, ())))  #790 (line in Coconut source)
        await self.format(self.formatter.formatterItemDone(path, done))  #791 (line in Coconut source)
        return pure(self.fail_fast and (isinstance)(result.resultStatus, Failure))  #792 (line in Coconut source)


    @_coconut_tco  #794 (line in Coconut source)
    def all(self, steps: T.List[_Step]) -> IO[T.Any]:  #794 (line in Coconut source)
        """Does all of the steps, until one says to stop."""  #795 (line in Coconut source)
        return _coconut_tail_call_of(loopM)(lambda i: pure(Right(())) if i == len(steps) else (  #796 (line in Coconut source)
            (fmap)(lambda stop: Right(()) if stop else Left(i + 1), self.step(i, steps[i]))), 0)  #797 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter', 'format_config', 'params', 'fail_fast', 'jobs'))  #796 (line in Coconut source)

@do  #801 (line in Coconut source)
async def runSpecForest(forest: Forest, config: Config) -> IO[T.List[(_coconut.typing.Tuple[Path, _F.Item])]]:  #802 (line in Coconut source)
    """
    runSpecForest :: [SpecTree ()] -> Config -> IO SpecResult
    """  #805 (line in Coconut source)
    seed = (await IO(  #806 (line in Coconut source)
        lambda: _random.randrange(2**31)) if  #807 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next(iter(config.configSeed), None)) is None else __coconut_none_coalesce_0__)  #806 (line in Coconut source)
    steps = _forest_steps((), (), _prepare(config, seed, forest))  #809 (line in Coconut source)
    examples = {i: step for i, step in enumerate(steps) if (isinstance)(step, _Example)}  #810 (line in Coconut source)
    if config.configFailOnEmpty and not examples and _items(forest):  #811 (line in Coconut source)
        await IO(  #812 (line in Coconut source)
            lambda: _sys.stderr.write(  #813 (line in Coconut source)
                "all spec items have been filtered; failing due to --fail-on=empty\n"))  #814 (line in Coconut source)
        await exitFailure  #817 (line in Coconut source)
    results: T.Any = await newIORef(())  #818 (line in Coconut source)
    format_config = await IO(lambda: _format_config(config, seed, len(examples), results))  #819 (line in Coconut source)
    formatter = next(iter(config.configFormatter), checks)  #820 (line in Coconut source)
    params = _params(config, seed)  #821 (line in Coconut source)
    sem = await newQSem(  #822 (line in Coconut source)
        max(1, next(iter(config.configConcurrentJobs), _os.cpu_count() or 1)))  #823 (line in Coconut source)
    parallel = {  #825 (line in Coconut source)
        i: step  #826 (line in Coconut source)
        for i, step in examples.items()  #827 (line in Coconut source)
        if step.item.itemIsParallelizable == Just(True)}  #828 (line in Coconut source)
    started = {i: await _start_job(sem, params, step) for i, step in parallel.items()}  #830 (line in Coconut source)
    run = _Run(formatter, format_config, params, config.configFailFast, started)  #831 (line in Coconut source)
    await run.format(formatter.formatterStarted)  #832 (line in Coconut source)
    await (  #833 (line in Coconut source)
        (finally_)(  #836 (line in Coconut source)
        (finally_)(  #835 (line in Coconut source)
        run.all(steps),  #834 (line in Coconut source)
        cancelMany(started.values())),  #835 (line in Coconut source)
        run.format(formatter.formatterDone)))  #836 (line in Coconut source)
    finished = await readIORef(results)  #838 (line in Coconut source)
    failed = [path for path, item in finished if (isinstance)(item.itemResult, Failure)]  #839 (line in Coconut source)
    await mapM_(  #840 (line in Coconut source)
        lambda path: IO(lambda: _write_report(path, _Report(seed, failed))),  #841 (line in Coconut source)
        config.configFailureReport)  #842 (line in Coconut source)
    return pure(list(finished))  #844 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSpecForest)  #801 (line in Coconut source)


def _summary(results: _coconut.typing.Iterable[(_coconut.typing.Tuple[Path, _F.Item])]) -> Summary:  #847 (line in Coconut source)
    _coconut_where_items_0 = [item for _, item in results]  #849 (line in Coconut source)


    return Summary(len(_coconut_where_items_0), len([item for item in _coconut_where_items_0 if (isinstance)(item.itemResult, Failure)]))  #848 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summary)  #847 (line in Coconut source)


@_coconut_tco  #852 (line in Coconut source)
def evalSpec(spec: Spec) -> IO[Forest]:  #852 (line in Coconut source)
    """
    evalSpec :: Config -> SpecWith a -> IO (Config, [SpecTree a])
    -- (without the config, which a Spec can't change here)
    """  #856 (line in Coconut source)
    if TYPE_CHECKING:  #857 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(forest) for [_coconut_wildcard, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #857 (line in Coconut source)
    else:  #857 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #857 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #857 (line in Coconut source)
            _coconut_match_check_9 = False  #857 (line in Coconut source)
            if TYPE_CHECKING:  #857 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #857 (line in Coconut source)
                forest = _coconut_sentinel  #857 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #857 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #857 (line in Coconut source)
            if _coconut_match_args_len == 1:  #857 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #857 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2):  #857 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_match_temp_59[1]  #857 (line in Coconut source)
                    if not _coconut_match_kwargs:  #857 (line in Coconut source)
                        _coconut_match_check_9 = True  #857 (line in Coconut source)
            if _coconut_match_check_9:  #857 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #857 (line in Coconut source)
            if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #857 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'spec.runSpecM |> fmap$(def ((_, forest)) => forest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #857 (line in Coconut source)
            if _coconut_match_check_9 is False:  #857 (line in Coconut source)
                raise _coconut_FunctionMatchError('spec.runSpecM |> fmap$(def ((_, forest)) => forest)', _coconut_match_args, _coconut_match_kwargs)  #857 (line in Coconut source)
            return forest  #857 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(forest) for [_coconut_wildcard, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), spec.runSpecM)  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalSpec)  #852 (line in Coconut source)


@_coconut_tco  #860 (line in Coconut source)
def runSpec(spec: Spec, config: Config=defaultConfig) -> IO[Summary]:  #860 (line in Coconut source)
    """
    runSpec :: Spec -> Config -> IO Summary
    -- without reading any options
    """  #864 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_summary, (bind)(evalSpec(spec), (lambda forest: runSpecForest(forest, config))))  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSpec)  #860 (line in Coconut source)


@do  #868 (line in Coconut source)
async def hspecWithResult(defaults: Config, spec: Spec) -> IO[Summary]:  #869 (line in Coconut source)
    """
    hspecWithResult :: Config -> Spec -> IO Summary
    """  #872 (line in Coconut source)
    args = await getArgs  #873 (line in Coconut source)
    config = await readConfig(defaults, args)  #874 (line in Coconut source)
    report = nothing if not config.configRerun else await IO(  #875 (line in Coconut source)
        lambda: next((_read_report(path) for path in config.configFailureReport), nothing))  #876 (line in Coconut source)
    forest = await evalSpec(spec)  #878 (line in Coconut source)
    results = await withArgs([], runSpecForest(forest, _apply_report(report, config)))  #879 (line in Coconut source)
    summary = _summary(results)  #880 (line in Coconut source)
    had_failed = any((r.paths for r in report))  #881 (line in Coconut source)
    return hspecWithResult(defaults, spec) if config.configRerunAllOnSuccess and had_failed and isSuccess(summary) else (  #882 (line in Coconut source)
        pure(summary))  #883 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecWithResult)  #868 (line in Coconut source)


@_coconut_tco  #887 (line in Coconut source)
def hspecResult(spec: Spec) -> IO[Summary]:  #887 (line in Coconut source)
    """
    hspecResult :: Spec -> IO Summary
    """  #890 (line in Coconut source)
    return _coconut_tail_call_of(hspecWithResult)(defaultConfig, spec)  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecResult)  #887 (line in Coconut source)


@_coconut_tco  #894 (line in Coconut source)
def hspecWith(config: Config, spec: Spec) -> IO[Unit]:  #894 (line in Coconut source)
    """
    hspecWith :: Config -> Spec -> IO ()
    """  #897 (line in Coconut source)
    return _coconut_tail_call_of((bind))(hspecWithResult(config, spec), evaluateSummary)  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecWith)  #894 (line in Coconut source)


@_coconut_tco  #901 (line in Coconut source)
def hspec(spec: Spec) -> IO[Unit]:  #901 (line in Coconut source)
    """
    hspec :: Spec -> IO ()
    -- runs a spec, shows the results, and exits with status 1 if anything failed
    """  #905 (line in Coconut source)
    return _coconut_tail_call_of(hspecWith)(defaultConfig, spec)  #906 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspec)  #901 (line in Coconut source)


__all__ = [  #909 (line in Coconut source)
    "readConfig",  #910 (line in Coconut source)
    "runSpecForest",  #911 (line in Coconut source)
    "hspecWithResult",  #912 (line in Coconut source)
    "hspec",  #913 (line in Coconut source)
    "runSpec",  #914 (line in Coconut source)
    "Summary",  #915 (line in Coconut source)
    "isSuccess",  #916 (line in Coconut source)
    "evaluateSummary",  #917 (line in Coconut source)
    "Config",  #918 (line in Coconut source)
    "defaultConfig",  #919 (line in Coconut source)
    "configAddFilter",  #920 (line in Coconut source)
    "filterPredicate",  #921 (line in Coconut source)
    "evalSpec",  #922 (line in Coconut source)
    "hspecResult",  #923 (line in Coconut source)
    "hspecWith"]  #924 (line in Coconut source)
