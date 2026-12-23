#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xce2df14

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from prelude.System.Environment import getArgs  #33 (line in Coconut source)
from prelude.System.Environment import getEnvironment  #33 (line in Coconut source)
from prelude.System.Environment import getProgName  #33 (line in Coconut source)
from prelude.System.Environment import withArgs  #33 (line in Coconut source)
from prelude.System.Exit import exitFailure  #34 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #34 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #35 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import Path  #36 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import Formatter  #36 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import FormatConfig  #36 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import checks  #36 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import specdoc  #36 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import progress  #36 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import failed_examples  #36 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import silent  #36 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import formatRequirement  #36 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import joinPath  #36 (line in Coconut source)
import prelude.Test.Hspec.Core.Formatters as _F  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Spec  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Tree  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Forest  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Node  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import NodeWithCleanup  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Leaf  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Item  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Params  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Result  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import ResultStatus  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Reason  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Error  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Success  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Pending  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Failure  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import safeEvaluate  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _filter_forest  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _focus_forest  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _items  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _map_items  #40 (line in Coconut source)


class Summary(_coconut.typing.NamedTuple("Summary", [("summaryExamples", 'int'), ("summaryFailures", 'int')])):  #59 (line in Coconut source)
    """
    data Summary = Summary {summaryExamples :: Int, summaryFailures :: Int}
    -- a Monoid
    """  #63 (line in Coconut source)

    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('summaryExamples', 'summaryFailures')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        summaryExamples: int  #59 (line in Coconut source)
        summaryFailures: int  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (summaryExamples, summaryFailures,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

    def __mappend__(self, other: Summary) -> Summary:  #65 (line in Coconut source)
        return Summary(self.summaryExamples + other.summaryExamples, self.summaryFailures + other.summaryFailures)  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __mempty__() -> Summary:  #69 (line in Coconut source)
        return Summary(0, 0)  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('summaryExamples', 'summaryFailures'))  #69 (line in Coconut source)

def isSuccess(summary: Summary) -> bool:  #72 (line in Coconut source)
    """
    isSuccess :: Summary -> Bool
    """  #75 (line in Coconut source)
    return summary.summaryFailures == 0  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def evaluateSummary(summary: Summary) -> IO[Unit]:  #79 (line in Coconut source)
    """
    evaluateSummary :: Summary -> IO ()
    -- exits with status 1 if anything failed
    """  #83 (line in Coconut source)
    if isSuccess(summary):  #84 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #84 (line in Coconut source)
    return exitFailure  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluateSummary)  #79 (line in Coconut source)


class Config(_coconut.typing.NamedTuple("Config", [("configIgnoreConfigFile", 'bool'), ("configDryRun", 'bool'), ("configFocusedOnly", 'bool'), ("configFailOnEmpty", 'bool'), ("configFailOnFocused", 'bool'), ("configFailOnPending", 'bool'), ("configFailOnEmptyDescription", 'bool'), ("configFailFast", 'bool'), ("configRandomize", 'bool'), ("configSeed", 'Maybe[int]'), ("configFailureReport", 'Maybe[str]'), ("configRerun", 'bool'), ("configRerunAllOnSuccess", 'bool'), ("configFilterPredicate", 'Maybe[_coconut.typing.Callable[[Path], bool]]'), ("configSkipPredicate", 'Maybe[_coconut.typing.Callable[[Path], bool]]'), ("configQuickCheckMaxSuccess", 'Maybe[int]'), ("configQuickCheckMaxDiscardRatio", 'Maybe[int]'), ("configQuickCheckMaxSize", 'Maybe[int]'), ("configQuickCheckMaxShrinks", 'Maybe[int]'), ("configColorMode", 'Maybe[bool]'), ("configUnicodeMode", 'Maybe[bool]'), ("configDiff", 'bool'), ("configDiffContext", 'Maybe[int]'), ("configTimes", 'bool'), ("configPrintCpuTime", 'bool'), ("configExpertMode", 'bool'), ("configFormatter", 'Maybe[Formatter]'), ("configConcurrentJobs", 'Maybe[int]')])):  #87 (line in Coconut source)
    """
    data Config = Config {configDryRun :: Bool, configFailFast :: Bool, configFilterPredicate :: Maybe (Path -> Bool), ...}
    -- change defaultConfig with _replace. configColorMode and
    --  configUnicodeMode are Nothing() to find out what's supported
    """  #121 (line in Coconut source)


#: defaultConfig :: Config
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('configIgnoreConfigFile', 'configDryRun', 'configFocusedOnly', 'configFailOnEmpty', 'configFailOnFocused', 'configFailOnPending', 'configFailOnEmptyDescription', 'configFailFast', 'configRandomize', 'configSeed', 'configFailureReport', 'configRerun', 'configRerunAllOnSuccess', 'configFilterPredicate', 'configSkipPredicate', 'configQuickCheckMaxSuccess', 'configQuickCheckMaxDiscardRatio', 'configQuickCheckMaxSize', 'configQuickCheckMaxShrinks', 'configColorMode', 'configUnicodeMode', 'configDiff', 'configDiffContext', 'configTimes', 'configPrintCpuTime', 'configExpertMode', 'configFormatter', 'configConcurrentJobs')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        configIgnoreConfigFile: bool  #87 (line in Coconut source)
        configDryRun: bool  #87 (line in Coconut source)
        configFocusedOnly: bool  #87 (line in Coconut source)
        configFailOnEmpty: bool  #87 (line in Coconut source)
        configFailOnFocused: bool  #87 (line in Coconut source)
        configFailOnPending: bool  #87 (line in Coconut source)
        configFailOnEmptyDescription: bool  #87 (line in Coconut source)
        configFailFast: bool  #87 (line in Coconut source)
        configRandomize: bool  #87 (line in Coconut source)
        configSeed: Maybe[int]  #87 (line in Coconut source)
        configFailureReport: Maybe[str]  #87 (line in Coconut source)
        configRerun: bool  #87 (line in Coconut source)
        configRerunAllOnSuccess: bool  #87 (line in Coconut source)
        configFilterPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]  #87 (line in Coconut source)
        configSkipPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]  #87 (line in Coconut source)
        configQuickCheckMaxSuccess: Maybe[int]  #87 (line in Coconut source)
        configQuickCheckMaxDiscardRatio: Maybe[int]  #87 (line in Coconut source)
        configQuickCheckMaxSize: Maybe[int]  #87 (line in Coconut source)
        configQuickCheckMaxShrinks: Maybe[int]  #87 (line in Coconut source)
        configColorMode: Maybe[bool]  #87 (line in Coconut source)
        configUnicodeMode: Maybe[bool]  #87 (line in Coconut source)
        configDiff: bool  #87 (line in Coconut source)
        configDiffContext: Maybe[int]  #87 (line in Coconut source)
        configTimes: bool  #87 (line in Coconut source)
        configPrintCpuTime: bool  #87 (line in Coconut source)
        configExpertMode: bool  #87 (line in Coconut source)
        configFormatter: Maybe[Formatter]  #87 (line in Coconut source)
        configConcurrentJobs: Maybe[int]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (configIgnoreConfigFile, configDryRun, configFocusedOnly, configFailOnEmpty, configFailOnFocused, configFailOnPending, configFailOnEmptyDescription, configFailFast, configRandomize, configSeed, configFailureReport, configRerun, configRerunAllOnSuccess, configFilterPredicate, configSkipPredicate, configQuickCheckMaxSuccess, configQuickCheckMaxDiscardRatio, configQuickCheckMaxSize, configQuickCheckMaxShrinks, configColorMode, configUnicodeMode, configDiff, configDiffContext, configTimes, configPrintCpuTime, configExpertMode, configFormatter, configConcurrentJobs,) = _coconut.data_field_getters(28)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    def __new__(cls,  #87 (line in Coconut source)
        configIgnoreConfigFile: bool=False,  #88 (line in Coconut source)
        configDryRun: bool=False,  #89 (line in Coconut source)
        configFocusedOnly: bool=False,  #90 (line in Coconut source)
        configFailOnEmpty: bool=False,  #91 (line in Coconut source)
        configFailOnFocused: bool=False,  #92 (line in Coconut source)
        configFailOnPending: bool=False,  #93 (line in Coconut source)
        configFailOnEmptyDescription: bool=False,  #94 (line in Coconut source)
        configFailFast: bool=False,  #95 (line in Coconut source)
        configRandomize: bool=False,  #96 (line in Coconut source)
        configSeed: Maybe[int]=nothing,  #97 (line in Coconut source)
        configFailureReport: Maybe[str]=nothing,  #98 (line in Coconut source)
        configRerun: bool=False,  #99 (line in Coconut source)
        configRerunAllOnSuccess: bool=False,  #100 (line in Coconut source)
        configFilterPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]=nothing,  #101 (line in Coconut source)
        configSkipPredicate: Maybe[_coconut.typing.Callable[[Path], bool]]=nothing,  #102 (line in Coconut source)
        configQuickCheckMaxSuccess: Maybe[int]=nothing,  #103 (line in Coconut source)
        configQuickCheckMaxDiscardRatio: Maybe[int]=nothing,  #104 (line in Coconut source)
        configQuickCheckMaxSize: Maybe[int]=nothing,  #105 (line in Coconut source)
        configQuickCheckMaxShrinks: Maybe[int]=nothing,  #106 (line in Coconut source)
        configColorMode: Maybe[bool]=nothing,  #107 (line in Coconut source)
        configUnicodeMode: Maybe[bool]=nothing,  #108 (line in Coconut source)
        configDiff: bool=True,  #109 (line in Coconut source)
        configDiffContext: Maybe[int]=Just(3),  #110 (line in Coconut source)
        configTimes: bool=False,  #111 (line in Coconut source)
        configPrintCpuTime: bool=False,  #112 (line in Coconut source)
        configExpertMode: bool=False,  #113 (line in Coconut source)
        configFormatter: Maybe[Formatter]=nothing,  #114 (line in Coconut source)
        configConcurrentJobs: Maybe[int]=nothing):  #115 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (configIgnoreConfigFile, configDryRun, configFocusedOnly, configFailOnEmpty, configFailOnFocused, configFailOnPending, configFailOnEmptyDescription, configFailFast, configRandomize, configSeed, configFailureReport, configRerun, configRerunAllOnSuccess, configFilterPredicate, configSkipPredicate, configQuickCheckMaxSuccess, configQuickCheckMaxDiscardRatio, configQuickCheckMaxSize, configQuickCheckMaxShrinks, configColorMode, configUnicodeMode, configDiff, configDiffContext, configTimes, configPrintCpuTime, configExpertMode, configFormatter, configConcurrentJobs))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17], 18: __new__.__defaults__[18], 19: __new__.__defaults__[19], 20: __new__.__defaults__[20], 21: __new__.__defaults__[21], 22: __new__.__defaults__[22], 23: __new__.__defaults__[23], 24: __new__.__defaults__[24], 25: __new__.__defaults__[25], 26: __new__.__defaults__[26], 27: __new__.__defaults__[27]}  #87 (line in Coconut source)
        _field_defaults = {"configIgnoreConfigFile": __new__.__defaults__[0], "configDryRun": __new__.__defaults__[1], "configFocusedOnly": __new__.__defaults__[2], "configFailOnEmpty": __new__.__defaults__[3], "configFailOnFocused": __new__.__defaults__[4], "configFailOnPending": __new__.__defaults__[5], "configFailOnEmptyDescription": __new__.__defaults__[6], "configFailFast": __new__.__defaults__[7], "configRandomize": __new__.__defaults__[8], "configSeed": __new__.__defaults__[9], "configFailureReport": __new__.__defaults__[10], "configRerun": __new__.__defaults__[11], "configRerunAllOnSuccess": __new__.__defaults__[12], "configFilterPredicate": __new__.__defaults__[13], "configSkipPredicate": __new__.__defaults__[14], "configQuickCheckMaxSuccess": __new__.__defaults__[15], "configQuickCheckMaxDiscardRatio": __new__.__defaults__[16], "configQuickCheckMaxSize": __new__.__defaults__[17], "configQuickCheckMaxShrinks": __new__.__defaults__[18], "configColorMode": __new__.__defaults__[19], "configUnicodeMode": __new__.__defaults__[20], "configDiff": __new__.__defaults__[21], "configDiffContext": __new__.__defaults__[22], "configTimes": __new__.__defaults__[23], "configPrintCpuTime": __new__.__defaults__[24], "configExpertMode": __new__.__defaults__[25], "configFormatter": __new__.__defaults__[26], "configConcurrentJobs": __new__.__defaults__[27]}  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('configIgnoreConfigFile', 'configDryRun', 'configFocusedOnly', 'configFailOnEmpty', 'configFailOnFocused', 'configFailOnPending', 'configFailOnEmptyDescription', 'configFailFast', 'configRandomize', 'configSeed', 'configFailureReport', 'configRerun', 'configRerunAllOnSuccess', 'configFilterPredicate', 'configSkipPredicate', 'configQuickCheckMaxSuccess', 'configQuickCheckMaxDiscardRatio', 'configQuickCheckMaxSize', 'configQuickCheckMaxShrinks', 'configColorMode', 'configUnicodeMode', 'configDiff', 'configDiffContext', 'configTimes', 'configPrintCpuTime', 'configExpertMode', 'configFormatter', 'configConcurrentJobs'))  #87 (line in Coconut source)

defaultConfig = Config()  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def configAddFilter(pred: _coconut.typing.Callable[[Path], bool], config: Config) -> Config:  #128 (line in Coconut source)
    """
    configAddFilter :: (Path -> Bool) -> Config -> Config
    -- also runs the examples that pred holds for (once there's a filter,
    --  only what one holds for runs)
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(configFilterPredicate=_either_of(config.configFilterPredicate, pred))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(configAddFilter)  #128 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def _either_of(old: Maybe[_coconut.typing.Callable[[Path], bool]], new: _coconut.typing.Callable[[Path], bool]) -> Maybe[_coconut.typing.Callable[[Path], bool]]:  #137 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('1 old, new', {"old": 'Maybe[_coconut.typing.Callable[[Path], bool]]', "new": '_coconut.typing.Callable[[Path], bool]', "return": 'Maybe[_coconut.typing.Callable[[Path], bool]]'})  #138 (line in Coconut source)
    def _either_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #137 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #137 (line in Coconut source)
        if not _coconut_match_check_0:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #139 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #139 (line in Coconut source)
                old = _coconut_sentinel  #139 (line in Coconut source)
                new = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just):  #139 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_1  #139 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_2[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                old = _coconut_match_set_name_old  #139 (line in Coconut source)
                new = _coconut_match_set_name_new  #139 (line in Coconut source)

                return _coconut_tail_call_of(Just)(lambda path: old(path) or new(path))  #139 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #140 (line in Coconut source)
                new = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #140 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_3  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                new = _coconut_match_set_name_new  #140 (line in Coconut source)

                return _coconut_tail_call_of(Just)(new)  #140 (line in Coconut source)



        if _coconut_match_check_0 is False:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _either_of:', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)




def filterPredicate(pattern: str) -> (_coconut.typing.Callable[[Path], bool]):  #143 (line in Coconut source)
    """
    filterPredicate :: String -> Path -> Bool
    """  #146 (line in Coconut source)
    return lambda path: pattern in joinPath(path) or pattern in formatRequirement(path)  #147 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterPredicate)  #143 (line in Coconut source)


class _Option(_coconut.typing.NamedTuple("_Option", [("short", 'str'), ("name", 'str'), ("parse", '_coconut.typing.Callable[[str], T.Any]'), ("change", '_coconut.typing.Callable[[Config, T.Any], Config]'), ("description", 'str'), ("arg", '_coconut.typing.Optional[str]')])):  #153 (line in Coconut source)
    """
    An option: parse gives what change puts into the config, or raises a
    ValueError. A flag has no arg, and parse and change get "yes" or "no".
    """  #164 (line in Coconut source)


    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('short', 'name', 'parse', 'change', 'description', 'arg')  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        short: str  #153 (line in Coconut source)
        name: str  #153 (line in Coconut source)
        parse: _coconut.typing.Callable[[str], T.Any]  #153 (line in Coconut source)
        change: _coconut.typing.Callable[[Config, T.Any], Config]  #153 (line in Coconut source)
        description: str  #153 (line in Coconut source)
        arg: _coconut.typing.Optional[str]  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (short, name, parse, change, description, arg,) = _coconut.data_field_getters(6)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    def __new__(cls,  #153 (line in Coconut source)
        short: str,  #154 (line in Coconut source)
        name: str,  #155 (line in Coconut source)
        parse: _coconut.typing.Callable[[str], T.Any],  #156 (line in Coconut source)
        change: _coconut.typing.Callable[[Config, T.Any], Config],  #157 (line in Coconut source)
        description: str,  #158 (line in Coconut source)
        arg: _coconut.typing.Optional[str]=None):  #159 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (short, name, parse, change, description, arg))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0]}  #153 (line in Coconut source)
        _field_defaults = {"arg": __new__.__defaults__[0]}  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('short', 'name', 'parse', 'change', 'description', 'arg'))  #153 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def _yes_or_no(text: str) -> bool:  #167 (line in Coconut source)
    return _coconut_tail_call_of(_lookup)({"yes": True, "no": False}, text)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yes_or_no)  #167 (line in Coconut source)


def _flag(name: str, field: str, description: str, short: str="") -> _Option:  #170 (line in Coconut source)
    return _Option(short, name, _yes_or_no, lambda config, on: config._replace(**{field: on}), description)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag)  #170 (line in Coconut source)


def _number(name: str, field: str, description: str, short: str="") -> _Option:  #174 (line in Coconut source)
    return _Option(short, name, int, lambda config, n: config._replace(**{field: Just(n)}), description, "N")  #175 (line in Coconut source)


#: the formatters that --format knows
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #174 (line in Coconut source)


_formatters = {  #179 (line in Coconut source)
    "checks": checks,  #180 (line in Coconut source)
    "specdoc": specdoc,  #181 (line in Coconut source)
    "progress": progress,  #182 (line in Coconut source)
    "failed-examples": failed_examples,  #183 (line in Coconut source)
    "silent": silent}  #184 (line in Coconut source)

_fail_on = {  #187 (line in Coconut source)
    "empty": "configFailOnEmpty",  #188 (line in Coconut source)
    "focused": "configFailOnFocused",  #189 (line in Coconut source)
    "pending": "configFailOnPending",  #190 (line in Coconut source)
    "empty-description": "configFailOnEmptyDescription"}  #191 (line in Coconut source)


def _parse_fail_on(text: str) -> T.List[str]:  #195 (line in Coconut source)
    return [_lookup(_fail_on, item) for item in text.split(",")]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_fail_on)  #195 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #198 (line in Coconut source)

def _lookup(options: T.Mapping[str, _coconut_typevar_A_0], name: str) -> _coconut_typevar_A_0:  #198 (line in Coconut source)
    if name not in options:  #199 (line in Coconut source)
        raise ValueError(name)  #200 (line in Coconut source)
    return options[name]  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #198 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _set_all(fields: _coconut.typing.Iterable[str], on: bool, config: Config) -> Config:  #204 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(**{field: on for field in fields})  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_all)  #204 (line in Coconut source)


_options = [  #207 (line in Coconut source)
    _Option(  #208 (line in Coconut source)
        "m", "match", filterPredicate, lambda config, pred: configAddFilter(pred, config),  #209 (line in Coconut source)
        "only run examples that match given PATTERN", "PATTERN"),  #210 (line in Coconut source)
    _Option(  #212 (line in Coconut source)
        "", "skip", filterPredicate, lambda config, pred: (  #213 (line in Coconut source)
            config._replace(configSkipPredicate=_either_of(config.configSkipPredicate, pred)))  #214 (line in Coconut source)
        , "skip examples that match given PATTERN", "PATTERN"),  #215 (line in Coconut source)
    _flag("dry-run", "configDryRun", "pretend that everything passed; don't verify anything"),  #217 (line in Coconut source)
    _flag("focused-only", "configFocusedOnly", "do not run anything, unless there are focused spec items"),  #218 (line in Coconut source)
    _Option(  #219 (line in Coconut source)
        "", "fail-on", _parse_fail_on, lambda config, fields: _set_all(fields, True, config),  #220 (line in Coconut source)
        "fail on given ITEMS, separated by commas: " + ", ".join(_fail_on), "ITEMS"),  #221 (line in Coconut source)
    _Option(  #223 (line in Coconut source)
        "", "no-fail-on", _parse_fail_on, lambda config, fields: _set_all(fields, False, config),  #224 (line in Coconut source)
        "do not fail on given ITEMS", "ITEMS"),  #225 (line in Coconut source)
    _Option(  #227 (line in Coconut source)
        "", "strict", _yes_or_no,  #228 (line in Coconut source)
        lambda config, on: _set_all(["configFailOnFocused", "configFailOnPending"], on, config),  #229 (line in Coconut source)
        "same as --fail-on=focused,pending"),  #230 (line in Coconut source)
    _flag("fail-fast", "configFailFast", "abort on first failure"),  #232 (line in Coconut source)
    _flag("randomize", "configRandomize", "randomize execution order"),  #233 (line in Coconut source)
    _flag(  #234 (line in Coconut source)
        "rerun", "configRerun", "rerun all examples that failed in the previous test run (needs --failure-report)", "r"),  #235 (line in Coconut source)
    _Option(  #237 (line in Coconut source)
        "", "failure-report", ident, lambda config, path: config._replace(configFailureReport=Just(path)),  #238 (line in Coconut source)
        "read/write a failure report for use with --rerun", "FILE"),  #239 (line in Coconut source)
    _flag(  #241 (line in Coconut source)
        "rerun-all-on-success", "configRerunAllOnSuccess",  #242 (line in Coconut source)
        "run everything after a previously failing rerun succeeds for the first time"),  #243 (line in Coconut source)
    _number("jobs", "configConcurrentJobs", "run at most N parallelizable tests simultaneously", "j"),  #245 (line in Coconut source)
    _number("seed", "configSeed", "used seed for --randomize and QuickCheck properties"),  #246 (line in Coconut source)
    _Option(  #247 (line in Coconut source)
        "f", "format", _coconut_partial(_lookup, _formatters), lambda config, fmt: config._replace(configFormatter=Just(fmt)),  #248 (line in Coconut source)
        "use a custom formatter; this can be one of " + ", ".join(_formatters), "NAME"),  #249 (line in Coconut source)
    _Option(  #251 (line in Coconut source)
        "", "color", _yes_or_no, lambda config, on: config._replace(configColorMode=Just(on)), "colorize the output"),  #252 (line in Coconut source)
    _Option(  #254 (line in Coconut source)
        "", "unicode", _yes_or_no, lambda config, on: config._replace(configUnicodeMode=Just(on)), "output unicode"),  #255 (line in Coconut source)
    _flag("diff", "configDiff", "show colorized diffs"),  #257 (line in Coconut source)
    _Option(  #258 (line in Coconut source)
        "", "diff-context", lambda text: nothing if text == "full" else Just(int(text)),  #259 (line in Coconut source)
        lambda config, n: config._replace(configDiffContext=n), "output N lines of diff context, or 'full'", "N"),  #260 (line in Coconut source)
    _flag("times", "configTimes", "report times for individual spec items"),  #262 (line in Coconut source)
    _flag("print-cpu-time", "configPrintCpuTime", "include used CPU time in summary"),  #263 (line in Coconut source)
    _flag("expert", "configExpertMode", "be less verbose"),  #264 (line in Coconut source)
    _number("qc-max-success", "configQuickCheckMaxSuccess", "successful tests before a property succeeds", "a"),  #265 (line in Coconut source)
    _number(  #266 (line in Coconut source)
        "qc-max-discard", "configQuickCheckMaxDiscardRatio", "discarded tests per successful one before giving up"),  #267 (line in Coconut source)
    _number("qc-max-size", "configQuickCheckMaxSize", "size to use for the biggest test cases"),  #269 (line in Coconut source)
    _number("qc-max-shrinks", "configQuickCheckMaxShrinks", "shrinks to perform before giving up"),  #270 (line in Coconut source)
    _flag("ignore-dot-hspec", "configIgnoreConfigFile", "do not read options from ~/.hspec and .hspec")]  #271 (line in Coconut source)


#: what --help parses as
_help = object()  #276 (line in Coconut source)


def _descriptions(opt: _Option) -> T.List[Option[T.Any]]:  #279 (line in Coconut source)
    """opt for getOpt, whose results are pairs of an _Option and its argument."""  #280 (line in Coconut source)
    return [Option(opt.short, [opt.name,], ReqArg(lambda text: (opt, text), opt.arg), opt.description),] if opt.arg is not None else [  #281 (line in Coconut source)
        Option(opt.short, [opt.name,], NoArg((opt, "yes")), opt.description),  #282 (line in Coconut source)
        Option("", ["no-" + opt.name,], NoArg((opt, "no")), "")]  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_descriptions)  #279 (line in Coconut source)


_help_option = Option("", ["help",], NoArg((_help, "")), "display this help and exit")  #287 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def _usage(name: str) -> str:  #290 (line in Coconut source)
    """What --help shows."""  #291 (line in Coconut source)
    return _coconut_tail_call_of(usageInfo)(f"Usage: {name} [OPTION]...\n\nOPTIONS", [_help_option,] + [  #292 (line in Coconut source)
        Option(  #293 (line in Coconut source)
            opt.short,  #294 (line in Coconut source)
            [opt.name,] if opt.arg is not None else ["[no-]" + opt.name,],  #295 (line in Coconut source)
            NoArg(None) if opt.arg is None else ReqArg(ident, opt.arg),  #296 (line in Coconut source)
            opt.description  #297 (line in Coconut source)
        ) for opt in _options])  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_usage)  #290 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _set_option(name: str, config: Config, setting: T.Any) -> Either[str, Config]:  #302 (line in Coconut source)
    """config with an option and its argument, or an error; name is how the option was given."""  #303 (line in Coconut source)
    _coconut_where_opt_0, _coconut_where_text_0 = setting  #307 (line in Coconut source)
    _coconut_where_parsed_0 = safe_call(_coconut_where_opt_0.parse, _coconut_where_text_0)  #308 (line in Coconut source)


    if _coconut_where_parsed_0.error is None:  #304 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_coconut_where_opt_0.change(config, _coconut_where_parsed_0.result))  #304 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"invalid argument `{_coconut_where_text_0}' for `{name}'")  #305 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_option)  #302 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _parse_options(args: _coconut.typing.Sequence[str], config: Config) -> Either[str, Config]:  #311 (line in Coconut source)
    """
    Reads the options in some arguments, giving an error message if there's
    something wrong with them.
    """  #315 (line in Coconut source)
    settings, others, errors = getOpt(  #316 (line in Coconut source)
        Permute(), [_help_option,] + [d for opt in _options for d in _descriptions(opt)], args)  #317 (line in Coconut source)
    problems = errors + [f"unexpected argument `{arg}'\n" for arg in others]  #319 (line in Coconut source)
    if problems:  #320 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problems[0].rstrip("\n"))  #320 (line in Coconut source)
    if all((opt is not _help for opt, _ in settings)):  #324 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(  #323 (line in Coconut source)
            foldM(  #321 (line in Coconut source)
                lambda config, setting: _set_option("--" + setting[0].name, config, setting), config, settings),  #322 (line in Coconut source)
            Left(""))  #323 (line in Coconut source)
    return _coconut_tail_call_of(Left)("")  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_options)  #311 (line in Coconut source)


@do  #328 (line in Coconut source)
async def _or_exit(result: Either[str, Config]) -> IO[Config]:  #329 (line in Coconut source)
    """
    The config, or an error message and exit (or the usage, for --help, whose
    message is empty).
    """  #333 (line in Coconut source)
    name = await getProgName  #334 (line in Coconut source)
    _coconut_case_match_to_0 = result  #335 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #336 (line in Coconut source)
    if TYPE_CHECKING:  #336 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #336 (line in Coconut source)
        _coconut_match_set_name_config = _coconut_sentinel  #336 (line in Coconut source)
        config = _coconut_sentinel  #336 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #336 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #336 (line in Coconut source)
            _coconut_match_set_name_config = _coconut_match_temp_4[0]  #336 (line in Coconut source)
            _coconut_case_match_check_0 = True  #336 (line in Coconut source)
    if _coconut_case_match_check_0:  #336 (line in Coconut source)
        config = _coconut_match_set_name_config  #336 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #336 (line in Coconut source)
        return pure(config)  #337 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #338 (line in Coconut source)
        if TYPE_CHECKING:  #338 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #338 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #338 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #338 (line in Coconut source)
            if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] == ""):  #338 (line in Coconut source)
                _coconut_case_match_check_0 = True  #338 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #338 (line in Coconut source)
            return (seqM)(IO(lambda: _sys.stdout.write(_usage(name))), exitSuccess)  #339 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #340 (line in Coconut source)
        if TYPE_CHECKING:  #340 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #340 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #340 (line in Coconut source)
            msg = _coconut_sentinel  #340 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #340 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #340 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_6[0]  #340 (line in Coconut source)
                _coconut_case_match_check_0 = True  #340 (line in Coconut source)
        if _coconut_case_match_check_0:  #340 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #340 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #340 (line in Coconut source)
            return (seqM)(IO(  #341 (line in Coconut source)
                lambda: _sys.stderr.write(f"{name}: {msg}\nTry `{name} --help' for more information.\n")),  #342 (line in Coconut source)
                exitFailure)  #343 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #335 (line in Coconut source)
        if TYPE_CHECKING:  #335 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #335 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #335 (line in Coconut source)
                _coconut.match_already_handled()  #335 (line in Coconut source)
            else:  #335 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #335 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #335 (line in Coconut source)
            try: assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #335 (line in Coconut source)
            finally: pass  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_exit)  #328 (line in Coconut source)


def _read_options_file(path: str) -> T.List[str]:  #346 (line in Coconut source)
    """The options in a config file, if there is one."""  #347 (line in Coconut source)
    if not _os.path.isfile(path):  #348 (line in Coconut source)
        return []  #349 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #350 (line in Coconut source)
        return _shlex.split(file.read(), comments=True)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_options_file)  #346 (line in Coconut source)


def _environment_options(env: T.Mapping[str, str]) -> T.List[(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[_Option, str])])]:  #354 (line in Coconut source)
    return [  #355 (line in Coconut source)
        (name, (opt, env[name]))  #356 (line in Coconut source)
        for opt in _options  #357 (line in Coconut source)
        for name in ["HSPEC_" + opt.name.upper().replace("-", "_"),]  #358 (line in Coconut source)
        if name in env]  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_environment_options)  #354 (line in Coconut source)


@do  #363 (line in Coconut source)
async def readConfig(config: Config, args: _coconut.typing.Sequence[str]) -> IO[Config]:  #364 (line in Coconut source)
    """
    readConfig :: Config -> [String] -> IO Config
    -- adds the options from the config files, the environment, and args
    """  #368 (line in Coconut source)
    env = dict(await getEnvironment)  #369 (line in Coconut source)
    given = await _or_exit(_parse_options(args, config))  #370 (line in Coconut source)
    files = [] if given.configIgnoreConfigFile or env.get("HSPEC_IGNORE_DOT_HSPEC") == "yes" else await IO(  #371 (line in Coconut source)
        lambda: _read_options_file(_os.path.expanduser("~/.hspec")) + _read_options_file(".hspec"))  #372 (line in Coconut source)
    from_files = await _or_exit(_parse_options(files + _shlex.split(env.get("HSPEC_OPTIONS", "")), config))  #374 (line in Coconut source)
    if TYPE_CHECKING:  #375 (line in Coconut source)
        _coconut_lambda_0 = (lambda config, _coconut_lambda_arg_1: ([(_set_option(name, config, setting)) for [name, setting] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #376 (line in Coconut source)
    else:  #375 (line in Coconut source)
        @_coconut_tco  #375 (line in Coconut source)
        @_coconut_match_params('2 config, _coconut_match_arg_1')  #375 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #375 (line in Coconut source)
            _coconut_match_check_1 = False  #375 (line in Coconut source)
            if TYPE_CHECKING:  #375 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_setting = _coconut_sentinel  #375 (line in Coconut source)
                config = _coconut_sentinel  #375 (line in Coconut source)
                name = _coconut_sentinel  #375 (line in Coconut source)
                setting = _coconut_sentinel  #375 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #375 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #375 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("config" not in _coconut_match_kwargs):  #375 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[0]  #375 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #375 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #375 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_7[0]  #375 (line in Coconut source)
                    _coconut_match_set_name_setting = _coconut_match_temp_7[1]  #375 (line in Coconut source)
                    if not _coconut_match_kwargs:  #375 (line in Coconut source)
                        _coconut_match_check_1 = True  #375 (line in Coconut source)
            if _coconut_match_check_1:  #375 (line in Coconut source)
                config = _coconut_match_set_name_config  #375 (line in Coconut source)
                name = _coconut_match_set_name_name  #375 (line in Coconut source)
                setting = _coconut_match_set_name_setting  #375 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #375 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (config, (name, setting)) => _set_option(name, config, setting)), from_files, _environment_options(env)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #375 (line in Coconut source)
            if _coconut_match_check_1 is False:  #375 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (config, (name, setting)) => _set_option(name, config, setting)), from_files, _environment_options(env)', _coconut_match_args, _coconut_match_kwargs)  #375 (line in Coconut source)
            return _coconut_tail_call_of(_set_option)(name, config, setting)  #376 (line in Coconut source)

    from_env = await _or_exit(  #375 (line in Coconut source)
        (asTypeOf)  #377 (line in Coconut source)
        (foldM(  #375 (line in Coconut source)
        (((lambda config, _coconut_lambda_arg_1: ([(_set_option(name, config, setting)) for [name, setting] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), from_files, _environment_options(env)),  #376 (line in Coconut source)
        Left("")))  #377 (line in Coconut source)
    return _or_exit(_parse_options(args, from_env))  #378 (line in Coconut source)


# Failure reports:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(readConfig)  #363 (line in Coconut source)


class _Report(_coconut.typing.NamedTuple("_Report", [("seed", 'int'), ("paths", 'T.List[Path]')])):  #384 (line in Coconut source)
    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ('seed', 'paths')  #384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        seed: int  #384 (line in Coconut source)
        paths: T.List[Path]  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, paths,) = _coconut.data_field_getters(2)  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed', 'paths'))  #384 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def _read_report(path: str) -> Maybe[_Report]:  #387 (line in Coconut source)
    if not _os.path.isfile(path):  #388 (line in Coconut source)
        return nothing  #389 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #390 (line in Coconut source)
        report = _json.load(file)  #391 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_Report(report["seed"], [(tuple(groups), name) for groups, name in report["paths"]]))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_report)  #387 (line in Coconut source)


def _write_report(path: str, report: _Report) -> Unit:  #395 (line in Coconut source)
    with open(path, "w", encoding="utf-8") as file:  #396 (line in Coconut source)
        _json.dump({"seed": report.seed, "paths": report.paths}, file)  #397 (line in Coconut source)
    return ()  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_report)  #395 (line in Coconut source)


if TYPE_CHECKING:  #401 (line in Coconut source)
    @_coconut_tco  #401 (line in Coconut source)
    def _apply_report(report: Maybe[_Report], config: Config) -> Config:  #401 (line in Coconut source)
        """Only runs what failed the last time, with the same seed."""  #401 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #401 (line in Coconut source)
else:  #401 (line in Coconut source)
    @_coconut_tco  #401 (line in Coconut source)
    @_coconut_match_params('1 report, config', {"report": 'Maybe[_Report]', "config": 'Config', "return": 'Config'})  #402 (line in Coconut source)
    def _apply_report(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #401 (line in Coconut source)
        """Only runs what failed the last time, with the same seed."""  #401 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #401 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #401 (line in Coconut source)

        if TYPE_CHECKING:  #401 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #401 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #401 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #401 (line in Coconut source)
        if not _coconut_match_check_2:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #404 (line in Coconut source)
            if TYPE_CHECKING:  #404 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_sentinel  #404 (line in Coconut source)
                _coconut_match_set_name_paths = _coconut_sentinel  #404 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_sentinel  #404 (line in Coconut source)
                seed = _coconut_sentinel  #404 (line in Coconut source)
                paths = _coconut_sentinel  #404 (line in Coconut source)
                config = _coconut_sentinel  #404 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #404 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just):  #404 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #404 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_temp_9  #404 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #404 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #404 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, _Report):  #404 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Report and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, _Report, '_Report', 2)  #404 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #404 (line in Coconut source)
                                _coconut_match_set_name_seed = _coconut_match_temp_12[0]  #404 (line in Coconut source)
                                _coconut_match_set_name_paths = _coconut_match_temp_12[1]  #404 (line in Coconut source)
                                if not _coconut_match_kwargs:  #404 (line in Coconut source)
                                    _coconut_match_check_2 = True  #404 (line in Coconut source)
            if _coconut_match_check_2:  #404 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #404 (line in Coconut source)
                paths = _coconut_match_set_name_paths  #404 (line in Coconut source)
                config = _coconut_match_set_name_config  #404 (line in Coconut source)

                return _coconut_tail_call_of(config._replace)(  #404 (line in Coconut source)
                    configSeed=(alt)(config.configSeed, Just(seed)),  #405 (line in Coconut source)
                    configFilterPredicate=(alt)(config.configFilterPredicate, (Just(lambda path: path in paths) if paths else nothing)))  #406 (line in Coconut source)

        if not _coconut_match_check_2:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #408 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_sentinel  #408 (line in Coconut source)
                config = _coconut_sentinel  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #408 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_temp_13  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_2 = True  #408 (line in Coconut source)
            if _coconut_match_check_2:  #408 (line in Coconut source)
                config = _coconut_match_set_name_config  #408 (line in Coconut source)

                return config  #408 (line in Coconut source)


# Running:



        if _coconut_match_check_2 is False:  #401 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply_report:', _coconut_match_args, _coconut_match_kwargs)  #401 (line in Coconut source)




class _coconut_union__Step(_coconut.union_base):  #414 (line in Coconut source)
    """
    What happens while a spec runs, in order. An example's cleanups are those
    of the groups it's in, innermost first, each with whether it's the last
    example in there.
    """  #419 (line in Coconut source)
    __slots__ = ()  #414 (line in Coconut source)
    if TYPE_CHECKING:  #414 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_GroupStarted], _coconut.typing.Type[_GroupDone], _coconut.typing.Type[_Example]], ...]]'  #414 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Step]]'  #414 (line in Coconut source)
    else:  #414 (line in Coconut source)
        _coconut_union_variants = ('_GroupStarted', '_GroupDone', '_Example')  #414 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Step'))(_coconut_union__Step)  #414 (line in Coconut source)
class _GroupStarted(_coconut_union__Step, _coconut.typing.NamedTuple("_GroupStarted", [("path", 'Path')]), _coconut.union_variant):  #420 (line in Coconut source)
    __slots__ = ()  #420 (line in Coconut source)
    _coconut_is_data = True  #420 (line in Coconut source)
    __match_args__ = ('path',)  #420 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #420 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #420 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #420 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #420 (line in Coconut source)
    def __eq__(self, other):  #420 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #420 (line in Coconut source)
    def __hash__(self):  #420 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #420 (line in Coconut source)
    if not TYPE_CHECKING:  #420 (line in Coconut source)
        path: Path  #420 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #420 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #420 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #420 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #420 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #420 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #420 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #420 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #420 (line in Coconut source)
class _GroupDone(_coconut_union__Step, _coconut.typing.NamedTuple("_GroupDone", [("path", 'Path')]), _coconut.union_variant):  #421 (line in Coconut source)
    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ('path',)  #421 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        path: Path  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #421 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #421 (line in Coconut source)
class _Example(_coconut_union__Step, _coconut.typing.NamedTuple("_Example", [("path", 'Path'), ("item", 'Item'), ("cleanups", 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]')]), _coconut.union_variant):  #422 (line in Coconut source)
    __slots__ = ()  #422 (line in Coconut source)
    _coconut_is_data = True  #422 (line in Coconut source)
    __match_args__ = ('path', 'item', 'cleanups')  #422 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #422 (line in Coconut source)
    def __eq__(self, other):  #422 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #422 (line in Coconut source)
    def __hash__(self):  #422 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #422 (line in Coconut source)
    if not TYPE_CHECKING:  #422 (line in Coconut source)
        path: Path  #422 (line in Coconut source)
        item: Item  #422 (line in Coconut source)
        cleanups: T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]  #422 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #422 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #422 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #422 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #422 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #422 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, item, cleanups,) = _coconut.data_field_getters(3)  #422 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #422 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'item', 'cleanups'))  #422 (line in Coconut source)


if TYPE_CHECKING:  #414 (line in Coconut source)
    _Step = _GroupStarted | _GroupDone | _Example  #414 (line in Coconut source)
else:  #414 (line in Coconut source)
    _coconut_union__Step.__union_variants__ = (_GroupStarted, _GroupDone, _Example)  #414 (line in Coconut source)
    _coconut_union__Step.__union__ = _coconut_union__Step  #414 (line in Coconut source)
    _Step = _coconut_union__Step  #414 (line in Coconut source)

if TYPE_CHECKING:  #425 (line in Coconut source)
    _Cleanups = _coconut.TypeAliasType("_Cleanups", 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]')  # type: _coconut.typing.TypeAlias  #425 (line in Coconut source)
else:  #425 (line in Coconut source)
    _Cleanups = _coconut_type_alias('_Cleanups', 'T.Tuple[(_coconut.typing.Tuple[IO[T.Any], bool]), ...]', _coconut.globals())  #425 (line in Coconut source)



if TYPE_CHECKING:  #428 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    def _steps(groups: T.Tuple[str, ...], cleanups: _Cleanups, tree: Tree) -> T.List[_Step]:  #428 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #428 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(groups: T.Tuple[str, ...], cleanups: _Cleanups, tree: Tree) -> None:  #428 (line in Coconut source)
        if _coconut.isinstance(tree, _coconut.unhandled_data_type(Node, 2)[0] or Node) or _coconut.isinstance(tree, _coconut.unhandled_data_type(NodeWithCleanup, 2)[0] or NodeWithCleanup) or _coconut.isinstance(tree, _coconut.unhandled_data_type(Leaf, 1)[0] or Leaf):  #428 (line in Coconut source)
            pass  #428 (line in Coconut source)
        else:  #428 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #428 (line in Coconut source)

else:  #428 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    @_coconut_match_params('3 groups, cleanups, tree', {"groups": 'T.Tuple[str, ...]', "cleanups": '_Cleanups', "tree": 'Tree', "return": 'T.List[_Step]'})  #429 (line in Coconut source)
    def _steps(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #428 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #428 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #428 (line in Coconut source)

        if TYPE_CHECKING:  #428 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #428 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #428 (line in Coconut source)
        if not _coconut_match_check_3:  #430 (line in Coconut source)
            if TYPE_CHECKING:  #430 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_sentinel  #430 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_sentinel  #430 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #430 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #430 (line in Coconut source)
                groups = _coconut_sentinel  #430 (line in Coconut source)
                cleanups = _coconut_sentinel  #430 (line in Coconut source)
                name = _coconut_sentinel  #430 (line in Coconut source)
                children = _coconut_sentinel  #430 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #430 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #430 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #430 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #430 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Node):  #430 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Node, 'Node', 2)  # type: _coconut_matched_fields  #430 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #430 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #430 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_15[1]  #430 (line in Coconut source)
                        if not _coconut_match_kwargs:  #430 (line in Coconut source)
                            _coconut_match_check_3 = True  #430 (line in Coconut source)
            if _coconut_match_check_3:  #430 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #430 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #430 (line in Coconut source)
                name = _coconut_match_set_name_name  #430 (line in Coconut source)
                children = _coconut_match_set_name_children  #430 (line in Coconut source)

                return ([_GroupStarted((groups, name)),]  #431 (line in Coconut source)
                    + _forest_steps(groups + (name,), cleanups, children)  #432 (line in Coconut source)
                    + [_GroupDone((groups, name)),])  #433 (line in Coconut source)

        if not _coconut_match_check_3:  #435 (line in Coconut source)
            if TYPE_CHECKING:  #435 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #435 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_sentinel  #435 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_sentinel  #435 (line in Coconut source)
                _coconut_match_set_name_cleanup = _coconut_sentinel  #435 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #435 (line in Coconut source)
                groups = _coconut_sentinel  #435 (line in Coconut source)
                cleanups = _coconut_sentinel  #435 (line in Coconut source)
                cleanup = _coconut_sentinel  #435 (line in Coconut source)
                children = _coconut_sentinel  #435 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #435 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #435 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #435 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NodeWithCleanup):  #435 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #435 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #435 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_17[0]  #435 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_17[1]  #435 (line in Coconut source)
                        if not _coconut_match_kwargs:  #435 (line in Coconut source)
                            _coconut_match_check_3 = True  #435 (line in Coconut source)
            if _coconut_match_check_3:  #435 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #435 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #435 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #435 (line in Coconut source)
                children = _coconut_match_set_name_children  #435 (line in Coconut source)

                return _coconut_tail_call_of(_forest_steps)(groups, ((cleanup, True),) + cleanups, children)  #436 (line in Coconut source)

        if not _coconut_match_check_3:  #437 (line in Coconut source)
            if TYPE_CHECKING:  #437 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #437 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_sentinel  #437 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_sentinel  #437 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #437 (line in Coconut source)
                groups = _coconut_sentinel  #437 (line in Coconut source)
                cleanups = _coconut_sentinel  #437 (line in Coconut source)
                item = _coconut_sentinel  #437 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("groups" not in _coconut_match_kwargs) and ("cleanups" not in _coconut_match_kwargs):  #437 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[0]  #437 (line in Coconut source)
                _coconut_match_set_name_cleanups = _coconut_match_args[1]  #437 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #437 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Leaf):  #437 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #437 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #437 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_19[0]  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_3 = True  #437 (line in Coconut source)
            if _coconut_match_check_3:  #437 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #437 (line in Coconut source)
                cleanups = _coconut_match_set_name_cleanups  #437 (line in Coconut source)
                item = _coconut_match_set_name_item  #437 (line in Coconut source)

                return [_Example((groups, item.itemRequirement), item, cleanups),]  #437 (line in Coconut source)



        if _coconut_match_check_3 is False:  #428 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _steps:', _coconut_match_args, _coconut_match_kwargs)  #428 (line in Coconut source)




def _forest_steps(groups: T.Tuple[str, ...], cleanups: _Cleanups, forest: Forest) -> T.List[_Step]:  #440 (line in Coconut source)
    _coconut_where_not_last_0 = tuple(((cleanup, False) for cleanup, _ in cleanups))  #445 (line in Coconut source)


    return [  #441 (line in Coconut source)
        step for i, tree in enumerate(forest)  #442 (line in Coconut source)
        for step in _steps(groups, cleanups if i == len(forest) - 1 else _coconut_where_not_last_0, tree)]  #443 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forest_steps)  #440 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def _with_result(func: _coconut.typing.Callable[[ResultStatus], ResultStatus], item: Item) -> Item:  #448 (line in Coconut source)
    """item, but with a different result."""  #449 (line in Coconut source)
    return _coconut_tail_call_of(item._replace)(itemExample=lambda params, hook:  #450 (line in Coconut source)
        ((fmap)(lambda result: Result(result.resultInfo, func(result.resultStatus)), item.itemExample(params, hook))))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_result)  #448 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def _fail_with(reason: str, status: ResultStatus) -> ResultStatus:  #455 (line in Coconut source)
    if (isinstance)(status, Failure):  #456 (line in Coconut source)
        return status  #456 (line in Coconut source)
    return _coconut_tail_call_of(Failure)(nothing, Reason(reason))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_with)  #455 (line in Coconut source)


if TYPE_CHECKING:  #459 (line in Coconut source)
    @_coconut_tco  #459 (line in Coconut source)
    def _fail_pending(status: ResultStatus) -> ResultStatus:  #459 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #459 (line in Coconut source)
else:  #459 (line in Coconut source)
    @_coconut_tco  #459 (line in Coconut source)
    @_coconut_match_params('0 status', {"status": 'ResultStatus', "return": 'ResultStatus'})  #460 (line in Coconut source)
    def _fail_pending(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #459 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #459 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #459 (line in Coconut source)

        if TYPE_CHECKING:  #459 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #459 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #459 (line in Coconut source)
        if not _coconut_match_check_4:  #461 (line in Coconut source)
            if TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_sentinel  #461 (line in Coconut source)
                location = _coconut_sentinel  #461 (line in Coconut source)
            if _coconut_match_args_len == 1:  #461 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #461 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Pending):  #461 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #461 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #461 (line in Coconut source)
                        _coconut_match_set_name_location = _coconut_match_temp_21[0]  #461 (line in Coconut source)
                        if not _coconut_match_kwargs:  #461 (line in Coconut source)
                            _coconut_match_check_4 = True  #461 (line in Coconut source)
            if _coconut_match_check_4:  #461 (line in Coconut source)
                location = _coconut_match_set_name_location  #461 (line in Coconut source)

                return _coconut_tail_call_of(Failure)(location, Reason("item is pending; failing due to --fail-on=pending"))  #461 (line in Coconut source)

        if not _coconut_match_check_4:  #462 (line in Coconut source)
            if TYPE_CHECKING:  #462 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #462 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #462 (line in Coconut source)
                status = _coconut_sentinel  #462 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)):  #462 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #462 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_22  #462 (line in Coconut source)
                if not _coconut_match_kwargs:  #462 (line in Coconut source)
                    _coconut_match_check_4 = True  #462 (line in Coconut source)
            if _coconut_match_check_4:  #462 (line in Coconut source)
                status = _coconut_match_set_name_status  #462 (line in Coconut source)

                return status  #462 (line in Coconut source)



        if _coconut_match_check_4 is False:  #459 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fail_pending:', _coconut_match_args, _coconut_match_kwargs)  #459 (line in Coconut source)




@_coconut_tco  #465 (line in Coconut source)
def _prepare_item(config: Config, item: Item) -> Item:  #465 (line in Coconut source)
    """item, as the options that make things fail say, and with a description."""  #466 (line in Coconut source)
    problems = [(  #467 (line in Coconut source)
            config.configFailOnEmptyDescription and not item.itemRequirement,  #469 (line in Coconut source)
            _coconut_partial(_fail_with, "item has no description; failing due to --fail-on=empty-description")), (  #470 (line in Coconut source)
            config.configFailOnFocused and item.itemIsFocused,  #473 (line in Coconut source)
            _coconut_partial(_fail_with, "item is focused; failing due to --fail-on=focused")),  #474 (line in Coconut source)
        (config.configFailOnPending, _fail_pending)]  #476 (line in Coconut source)
    named = item._replace(itemRequirement=item.itemRequirement or "(unspecified behavior)")  #478 (line in Coconut source)
    checked = reduce(lambda x, func: _with_result(func, x), [func for applies, func in problems if applies], named)  #479 (line in Coconut source)
    if config.configDryRun:  #480 (line in Coconut source)
        return _coconut_tail_call_of(checked._replace)(itemExample=const(IO.__pure__(Result("", Success()))))  #480 (line in Coconut source)
    return checked  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepare_item)  #465 (line in Coconut source)


def _selected(config: Config, path: Path, item: Item) -> bool:  #483 (line in Coconut source)
    """Whether to run item."""  #484 (line in Coconut source)
    return item.itemIsFocused and all((pred(path) for pred in config.configFilterPredicate)) and not any(  #485 (line in Coconut source)
        (pred(path) for pred in config.configSkipPredicate))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selected)  #483 (line in Coconut source)


if TYPE_CHECKING:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    def _shuffle_tree(rng: _random.Random, tree: Tree) -> Tree:  #490 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #490 (line in Coconut source)
else:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    @_coconut_match_params('2 rng, tree', {"rng": '_random.Random', "tree": 'Tree', "return": 'Tree'})  #491 (line in Coconut source)
    def _shuffle_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #490 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #490 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #490 (line in Coconut source)

        if TYPE_CHECKING:  #490 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #490 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #490 (line in Coconut source)
        if not _coconut_match_check_5:  #492 (line in Coconut source)
            if TYPE_CHECKING:  #492 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_sentinel  #492 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #492 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #492 (line in Coconut source)
                rng = _coconut_sentinel  #492 (line in Coconut source)
                name = _coconut_sentinel  #492 (line in Coconut source)
                children = _coconut_sentinel  #492 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rng" not in _coconut_match_kwargs):  #492 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_args[0]  #492 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #492 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Node):  #492 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Node, 'Node', 2)  # type: _coconut_matched_fields  #492 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #492 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #492 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_24[1]  #492 (line in Coconut source)
                        if not _coconut_match_kwargs:  #492 (line in Coconut source)
                            _coconut_match_check_5 = True  #492 (line in Coconut source)
            if _coconut_match_check_5:  #492 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #492 (line in Coconut source)
                name = _coconut_match_set_name_name  #492 (line in Coconut source)
                children = _coconut_match_set_name_children  #492 (line in Coconut source)

                return _coconut_tail_call_of(Node)(name, _shuffle(rng, children))  #492 (line in Coconut source)

        if not _coconut_match_check_5:  #493 (line in Coconut source)
            if TYPE_CHECKING:  #493 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #493 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_sentinel  #493 (line in Coconut source)
                _coconut_match_set_name_cleanup = _coconut_sentinel  #493 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #493 (line in Coconut source)
                rng = _coconut_sentinel  #493 (line in Coconut source)
                cleanup = _coconut_sentinel  #493 (line in Coconut source)
                children = _coconut_sentinel  #493 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rng" not in _coconut_match_kwargs):  #493 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_args[0]  #493 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #493 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, NodeWithCleanup):  #493 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, NodeWithCleanup, 'NodeWithCleanup', 2)  # type: _coconut_matched_fields  #493 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #493 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_26[0]  #493 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_26[1]  #493 (line in Coconut source)
                        if not _coconut_match_kwargs:  #493 (line in Coconut source)
                            _coconut_match_check_5 = True  #493 (line in Coconut source)
            if _coconut_match_check_5:  #493 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #493 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #493 (line in Coconut source)
                children = _coconut_match_set_name_children  #493 (line in Coconut source)

                return _coconut_tail_call_of(NodeWithCleanup)(cleanup, _shuffle(rng, children))  #493 (line in Coconut source)

        if not _coconut_match_check_5:  #494 (line in Coconut source)
            if TYPE_CHECKING:  #494 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #494 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_sentinel  #494 (line in Coconut source)
                leaf = _coconut_sentinel  #494 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)):  #494 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #494 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_match_temp_27  #494 (line in Coconut source)
                if not _coconut_match_kwargs:  #494 (line in Coconut source)
                    _coconut_match_check_5 = True  #494 (line in Coconut source)
            if _coconut_match_check_5:  #494 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #494 (line in Coconut source)

                return leaf  #494 (line in Coconut source)



        if _coconut_match_check_5 is False:  #490 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shuffle_tree:', _coconut_match_args, _coconut_match_kwargs)  #490 (line in Coconut source)




def _shuffle(rng: _random.Random, forest: Forest) -> Forest:  #497 (line in Coconut source)
    return tuple((_shuffle_tree(rng, tree) for tree in rng.sample(forest, len(forest))))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shuffle)  #497 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def _prepare(config: Config, seed: int, forest: Forest) -> Forest:  #501 (line in Coconut source)
    """The examples to run, in order."""  #502 (line in Coconut source)
    _coconut_where_prepared_0 = tuple((_map_items(_coconut_partial(_prepare_item, config), tree) for tree in forest))  #504 (line in Coconut source)
    _coconut_where_focused_0 = _coconut_where_prepared_0 if config.configFocusedOnly else _focus_forest(_coconut_where_prepared_0)  #505 (line in Coconut source)
    _coconut_where_selected_0 = _filter_forest(_coconut_partial(_selected, config), (), _coconut_where_focused_0)  #506 (line in Coconut source)


    if config.configRandomize:  #503 (line in Coconut source)
        return _coconut_tail_call_of(_shuffle)(_random.Random(seed), _coconut_where_selected_0)  #503 (line in Coconut source)
    return _coconut_where_selected_0  #503 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepare)  #501 (line in Coconut source)


@do  #509 (line in Coconut source)
async def _timed(action: IO[Result]) -> IO[(_coconut.typing.Tuple[float, Result])]:  #510 (line in Coconut source)
    start = await IO(_time.monotonic)  #511 (line in Coconut source)
    result = await safeEvaluate(action)  #512 (line in Coconut source)
    end = await IO(_time.monotonic)  #513 (line in Coconut source)
    return pure((end - start, result))  #514 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #509 (line in Coconut source)


if TYPE_CHECKING:  #517 (line in Coconut source)
    _Timed = _coconut.TypeAliasType("_Timed", '(_coconut.typing.Tuple[float, Result])')  # type: _coconut.typing.TypeAlias  #517 (line in Coconut source)
else:  #517 (line in Coconut source)
    _Timed = _coconut_type_alias('_Timed', '(_coconut.typing.Tuple[float, Result])', _coconut.globals())  #517 (line in Coconut source)



@_coconut_tco  #520 (line in Coconut source)
def _start_job(sem: QSem, params: Params, step: _Example) -> IO[Async[_Timed]]:  #520 (line in Coconut source)
    return _coconut_tail_call_of(async_)(bracket_(waitQSem(sem), signalQSem(sem), _timed(step.item.itemExample(params, _no_hook))))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_job)  #520 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def _no_hook(run: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[T.Any]:  #524 (line in Coconut source)
    return _coconut_tail_call_of(run)(())  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_hook)  #524 (line in Coconut source)


if TYPE_CHECKING:  #527 (line in Coconut source)
    @_coconut_tco  #527 (line in Coconut source)
    def _merged(result: Result, cleanup: ResultStatus) -> Result:  #527 (line in Coconut source)
        """A result, after a cleanup's."""  #527 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #527 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(result: Result, cleanup: ResultStatus) -> None:  #527 (line in Coconut source)
        if _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Success, 0)[0] or Success) or _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Pending, 2)[0] or Pending) and _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Failure, 2)[0] or Failure):  #527 (line in Coconut source)
            pass  #527 (line in Coconut source)
        elif _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Pending, 2)[0] or Pending):  #527 (line in Coconut source)
            _coconut.match_unhandled(cleanup)  #527 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #527 (line in Coconut source)
                pass  #527 (line in Coconut source)
            else:  #527 (line in Coconut source)
                _coconut.match_must_be_total(result)  #527 (line in Coconut source)
        elif _coconut.isinstance(cleanup, _coconut.unhandled_data_type(Failure, 2)[0] or Failure):  #527 (line in Coconut source)
            _coconut.match_unhandled(cleanup)  #527 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = _coconut.fields_of(Failure)(cleanup)[1]  #527 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #527 (line in Coconut source)
                pass  #527 (line in Coconut source)
            else:  #527 (line in Coconut source)
                _coconut.match_must_be_total(result)  #527 (line in Coconut source)
        else:  #527 (line in Coconut source)
            _coconut.match_unhandled(cleanup)  #527 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #527 (line in Coconut source)
                pass  #527 (line in Coconut source)
            else:  #527 (line in Coconut source)
                _coconut.match_must_be_total(result)  #527 (line in Coconut source)

else:  #527 (line in Coconut source)
    @_coconut_tco  #527 (line in Coconut source)
    @_coconut_match_params('2 result, cleanup', {"result": 'Result', "cleanup": 'ResultStatus', "return": 'Result'})  #528 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #527 (line in Coconut source)
        """A result, after a cleanup's."""  #527 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #527 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #527 (line in Coconut source)

        if TYPE_CHECKING:  #527 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #527 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #527 (line in Coconut source)
        if not _coconut_match_check_6:  #530 (line in Coconut source)
            if TYPE_CHECKING:  #530 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #530 (line in Coconut source)
                result = _coconut_sentinel  #530 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #530 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[0]  #530 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #530 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Success):  #530 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Success, 'Success', 0)  # type: _coconut_matched_fields  #530 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #530 (line in Coconut source)
                        if not _coconut_match_kwargs:  #530 (line in Coconut source)
                            _coconut_match_check_6 = True  #530 (line in Coconut source)
            if _coconut_match_check_6:  #530 (line in Coconut source)
                result = _coconut_match_set_name_result  #530 (line in Coconut source)

                return result  #530 (line in Coconut source)

        if not _coconut_match_check_6:  #531 (line in Coconut source)
            if TYPE_CHECKING:  #531 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #531 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #531 (line in Coconut source)
                result = _coconut_sentinel  #531 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #531 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[0]  #531 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #531 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Result):  #531 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Result, 'Result', 2)  # type: _coconut_matched_fields  #531 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #531 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31[1]  #531 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_32, Failure):  #531 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #531 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #531 (line in Coconut source)
                                if not _coconut_match_kwargs:  #531 (line in Coconut source)
                                    _coconut_match_check_6 = True  #531 (line in Coconut source)
            if _coconut_match_check_6:  #531 (line in Coconut source)
                result = _coconut_match_set_name_result  #531 (line in Coconut source)

                return result  #531 (line in Coconut source)

        if not _coconut_match_check_6:  #532 (line in Coconut source)
            if not TYPE_CHECKING:  #532 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Result)) if _coconut_match_args_len == 2 else False  #532 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #532 (line in Coconut source)
                if TYPE_CHECKING:  #532 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #532 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #532 (line in Coconut source)
                    result = _coconut_sentinel  #532 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #532 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[0]  #532 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #532 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #532 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_34, Result)) and (_coconut.isinstance(_coconut_match_temp_35, Pending)):  #532 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Result, 'Result', 2)  # type: _coconut_matched_fields  #532 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #532 (line in Coconut source)
                        if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_37 is not None):  #532 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_36[1]  #532 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_38, Pending):  #532 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #532 (line in Coconut source)
                                if _coconut_match_temp_39 is not None:  #532 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #532 (line in Coconut source)
                                        _coconut_match_check_6 = True  #532 (line in Coconut source)
                if _coconut_match_check_6:  #532 (line in Coconut source)
                    result = _coconut_match_set_name_result  #532 (line in Coconut source)

                    return result  #532 (line in Coconut source)

        if not _coconut_match_check_6:  #533 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #533 (line in Coconut source)
                if TYPE_CHECKING:  #533 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #533 (line in Coconut source)
                    _coconut_match_set_name_info = _coconut_sentinel  #533 (line in Coconut source)
                    _coconut_match_set_name_location = _coconut_sentinel  #533 (line in Coconut source)
                    _coconut_match_set_name_preface = _coconut_sentinel  #533 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_sentinel  #533 (line in Coconut source)
                    info = _coconut_sentinel  #533 (line in Coconut source)
                    location = _coconut_sentinel  #533 (line in Coconut source)
                    preface = _coconut_sentinel  #533 (line in Coconut source)
                    exc = _coconut_sentinel  #533 (line in Coconut source)
                if _coconut_match_args_len == 2:  #533 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #533 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1]  #533 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_40, Result)) and (_coconut.isinstance(_coconut_match_temp_41, Failure)):  #533 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Result, 'Result', 2)  # type: _coconut_matched_fields  #533 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #533 (line in Coconut source)
                        if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #533 (line in Coconut source)
                            _coconut_match_set_name_info = _coconut_match_temp_42[0]  #533 (line in Coconut source)
                            _coconut_match_set_name_location = _coconut_match_temp_43[0]  #533 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43[1]  #533 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_44, Error):  #533 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Error, 'Error', 2)  # type: _coconut_matched_fields  #533 (line in Coconut source)
                                if _coconut_match_temp_45 is not None:  #533 (line in Coconut source)
                                    _coconut_match_set_name_preface = _coconut_match_temp_45[0]  #533 (line in Coconut source)
                                    _coconut_match_set_name_exc = _coconut_match_temp_45[1]  #533 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #533 (line in Coconut source)
                                        _coconut_match_check_6 = True  #533 (line in Coconut source)
                if _coconut_match_check_6:  #533 (line in Coconut source)
                    info = _coconut_match_set_name_info  #533 (line in Coconut source)
                    location = _coconut_match_set_name_location  #533 (line in Coconut source)
                    preface = _coconut_match_set_name_preface  #533 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #533 (line in Coconut source)

                    return _coconut_tail_call_of(Result)(info, Failure(location, Error((alt)(preface, Just("in afterAll-hook:")), exc)))  #534 (line in Coconut source)

        if not _coconut_match_check_6:  #535 (line in Coconut source)
            if TYPE_CHECKING:  #535 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #535 (line in Coconut source)
                _coconut_match_set_name_info = _coconut_sentinel  #535 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #535 (line in Coconut source)
                info = _coconut_sentinel  #535 (line in Coconut source)
                status = _coconut_sentinel  #535 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #535 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #535 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #535 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Result):  #535 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Result, 'Result', 2)  # type: _coconut_matched_fields  #535 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_47  #535 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #535 (line in Coconut source)
                        _coconut_match_set_name_info = _coconut_match_temp_48[0]  #535 (line in Coconut source)
                        if not _coconut_match_kwargs:  #535 (line in Coconut source)
                            _coconut_match_check_6 = True  #535 (line in Coconut source)
            if _coconut_match_check_6:  #535 (line in Coconut source)
                info = _coconut_match_set_name_info  #535 (line in Coconut source)
                status = _coconut_match_set_name_status  #535 (line in Coconut source)

                return _coconut_tail_call_of(Result)(info, status)  #535 (line in Coconut source)



        if _coconut_match_check_6 is False:  #527 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merged:', _coconut_match_args, _coconut_match_kwargs)  #527 (line in Coconut source)




@do  #538 (line in Coconut source)
async def _clean_up(fail_fast: bool, timed: _Timed, cleanup: (_coconut.typing.Tuple[IO[T.Any], bool])) -> IO[_Timed]:  #539 (line in Coconut source)
    """Runs a cleanup after an example, if it's the last one to run in the group."""  #540 (line in Coconut source)
    action, is_last = cleanup  #541 (line in Coconut source)
    seconds, result = timed  #542 (line in Coconut source)
    if not is_last and not (fail_fast and (isinstance)(result.resultStatus, Failure)):  #543 (line in Coconut source)
        return pure(timed)  #544 (line in Coconut source)
    more_seconds, cleaned = await _timed((fmap)(const(Result("", Success())), action))  #545 (line in Coconut source)
    return pure((seconds + more_seconds, _merged(result, cleaned.resultStatus)))  #546 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean_up)  #538 (line in Coconut source)


if TYPE_CHECKING:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def _located(item: Item, status: ResultStatus) -> ResultStatus:  #549 (line in Coconut source)
        """A failure that doesn't know where it is happened where the example is."""  #549 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #549 (line in Coconut source)
else:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    @_coconut_match_params('0 item, status', {"item": 'Item', "status": 'ResultStatus', "return": 'ResultStatus'})  #550 (line in Coconut source)
    def _located(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #549 (line in Coconut source)
        """A failure that doesn't know where it is happened where the example is."""  #549 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #549 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #549 (line in Coconut source)

        if TYPE_CHECKING:  #549 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #549 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #549 (line in Coconut source)
        if not _coconut_match_check_7:  #552 (line in Coconut source)
            if TYPE_CHECKING:  #552 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #552 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_sentinel  #552 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_sentinel  #552 (line in Coconut source)
                item = _coconut_sentinel  #552 (line in Coconut source)
                location = _coconut_sentinel  #552 (line in Coconut source)
                reason = _coconut_sentinel  #552 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("item" not in _coconut_match_kwargs):  #552 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[0]  #552 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #552 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Failure):  #552 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Failure, 'Failure', 2)  # type: _coconut_matched_fields  #552 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #552 (line in Coconut source)
                        _coconut_match_set_name_location = _coconut_match_temp_50[0]  #552 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_50[1]  #552 (line in Coconut source)
                        if not _coconut_match_kwargs:  #552 (line in Coconut source)
                            _coconut_match_check_7 = True  #552 (line in Coconut source)
            if _coconut_match_check_7:  #552 (line in Coconut source)
                item = _coconut_match_set_name_item  #552 (line in Coconut source)
                location = _coconut_match_set_name_location  #552 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #552 (line in Coconut source)

                return _coconut_tail_call_of(Failure)((alt)(location, item.itemLocation), reason)  #552 (line in Coconut source)

        if not _coconut_match_check_7:  #553 (line in Coconut source)
            if TYPE_CHECKING:  #553 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #553 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #553 (line in Coconut source)
                status = _coconut_sentinel  #553 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #553 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #553 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_51  #553 (line in Coconut source)
                if not _coconut_match_kwargs:  #553 (line in Coconut source)
                    _coconut_match_check_7 = True  #553 (line in Coconut source)
            if _coconut_match_check_7:  #553 (line in Coconut source)
                status = _coconut_match_set_name_status  #553 (line in Coconut source)

                return status  #553 (line in Coconut source)



        if _coconut_match_check_7 is False:  #549 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _located:', _coconut_match_args, _coconut_match_kwargs)  #549 (line in Coconut source)




@_coconut_tco  #556 (line in Coconut source)
def _params(config: Config, seed: int) -> Params:  #556 (line in Coconut source)
    """How to run properties."""  #557 (line in Coconut source)
    return _coconut_tail_call_of(Params)(stdArgs._replace(seed=seed, **{name: n for name, option in [  #558 (line in Coconut source)
        ("maxSuccess", config.configQuickCheckMaxSuccess),  #559 (line in Coconut source)
        ("maxDiscardRatio", config.configQuickCheckMaxDiscardRatio),  #560 (line in Coconut source)
        ("maxSize", config.configQuickCheckMaxSize),  #561 (line in Coconut source)
        ("maxShrinks", config.configQuickCheckMaxShrinks)  #562 (line in Coconut source)
        ] for n in option}))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params)  #556 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def _format_config(config: Config, seed: int, total: int, results: T.Any) -> FormatConfig:  #566 (line in Coconut source)
    """What the formatter gets, which depends on what the terminal can do."""  #567 (line in Coconut source)
    env = _os.environ  #568 (line in Coconut source)
    github = env.get("GITHUB_ACTIONS") == "true"  #569 (line in Coconut source)
    terminal = _sys.stdout.isatty()  #570 (line in Coconut source)
    color = next(iter(config.configColorMode), github or (terminal and "NO_COLOR" not in env))  #571 (line in Coconut source)
    encoding = (getattr(_sys.stdout, "encoding", None) or "").lower()  #572 (line in Coconut source)
    return _coconut_tail_call_of(FormatConfig)(  #573 (line in Coconut source)
        write=_write,  #574 (line in Coconut source)
        results=results,  #575 (line in Coconut source)
        startTime=_time.monotonic(),  #576 (line in Coconut source)
        startCPUTime=_time.process_time(),  #577 (line in Coconut source)
        useColor=color,  #578 (line in Coconut source)
        reportProgress=color and terminal and not github,  #579 (line in Coconut source)
        outputUnicode=next(iter(config.configUnicodeMode), encoding.startswith("utf")),  #580 (line in Coconut source)
        useDiff=config.configDiff,  #581 (line in Coconut source)
        diffContext=config.configDiffContext,  #582 (line in Coconut source)
        printTimes=config.configTimes,  #583 (line in Coconut source)
        printCpuTime=config.configPrintCpuTime,  #584 (line in Coconut source)
        usedSeed=seed,  #585 (line in Coconut source)
        expectedTotalCount=total,  #586 (line in Coconut source)
        expertMode=config.configExpertMode)  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_config)  #566 (line in Coconut source)


def _write(text: str) -> Unit:  #591 (line in Coconut source)
    _sys.stdout.write(text)  #592 (line in Coconut source)
    _sys.stdout.flush()  #593 (line in Coconut source)
    return ()  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #591 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("formatter", 'Formatter'), ("format_config", 'FormatConfig'), ("params", 'Params'), ("fail_fast", 'bool'), ("jobs", 'T.Mapping[int, Async[_Timed]]')])):  #597 (line in Coconut source)
    """A run of a spec, with the examples that are already running, by their steps' numbers."""  #604 (line in Coconut source)

    __slots__ = ()  #597 (line in Coconut source)
    _coconut_is_data = True  #597 (line in Coconut source)
    __match_args__ = ('formatter', 'format_config', 'params', 'fail_fast', 'jobs')  #597 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #597 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #597 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #597 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #597 (line in Coconut source)
    def __eq__(self, other):  #597 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #597 (line in Coconut source)
    def __hash__(self):  #597 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #597 (line in Coconut source)
    if not TYPE_CHECKING:  #597 (line in Coconut source)
        formatter: Formatter  #597 (line in Coconut source)
        format_config: FormatConfig  #597 (line in Coconut source)
        params: Params  #597 (line in Coconut source)
        fail_fast: bool  #597 (line in Coconut source)
        jobs: T.Mapping[int, Async[_Timed]]  #597 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #597 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #597 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #597 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #597 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #597 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter, format_config, params, fail_fast, jobs,) = _coconut.data_field_getters(5)  #597 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #597 (line in Coconut source)

    @_coconut_tco  #606 (line in Coconut source)
    def format(self, action: _F.FormatM[T.Any]) -> IO[T.Any]:  #606 (line in Coconut source)
        return _coconut_tail_call_of(action.runFormatM)(self.format_config)  #606 (line in Coconut source)


    if TYPE_CHECKING:  #608 (line in Coconut source)
        @_coconut_tco  #608 (line in Coconut source)
        def step(self, i: int, step: _Step) -> IO[bool]:  #608 (line in Coconut source)
            """Does a step, and says whether to stop after it."""  #608 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #608 (line in Coconut source)
    else:  #608 (line in Coconut source)
        @_coconut_tco  #608 (line in Coconut source)
        @_coconut_match_params('3 self, i, step', {"i": 'int', "step": '_Step', "return": 'IO[bool]'}, classdict=_coconut.locals())  #609 (line in Coconut source)
        def step(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #608 (line in Coconut source)
            """Does a step, and says whether to stop after it."""  #608 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #608 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #608 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #608 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #608 (line in Coconut source)
            if TYPE_CHECKING:  #608 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #608 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #608 (line in Coconut source)
            if not _coconut_match_check_8:  #611 (line in Coconut source)
                if TYPE_CHECKING:  #611 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #611 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #611 (line in Coconut source)
                    self = _coconut_sentinel  #611 (line in Coconut source)
                    path = _coconut_sentinel  #611 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("self" not in _coconut_match_kwargs):  #611 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #611 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[2]  #611 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, _GroupStarted):  #611 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is _GroupStarted and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, _GroupStarted, '_GroupStarted', 1)  #611 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #611 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_53[0]  #611 (line in Coconut source)
                            if not _coconut_match_kwargs:  #611 (line in Coconut source)
                                _coconut_match_check_8 = True  #611 (line in Coconut source)
                if _coconut_match_check_8:  #611 (line in Coconut source)
                    self = _coconut_match_set_name_self  #611 (line in Coconut source)
                    path = _coconut_match_set_name_path  #611 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(self.format(self.formatter.formatterGroupStarted(path)), pure(False))  #611 (line in Coconut source)

            if not _coconut_match_check_8:  #612 (line in Coconut source)
                if TYPE_CHECKING:  #612 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #612 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #612 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #612 (line in Coconut source)
                    self = _coconut_sentinel  #612 (line in Coconut source)
                    path = _coconut_sentinel  #612 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("self" not in _coconut_match_kwargs):  #612 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #612 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[2]  #612 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, _GroupDone):  #612 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is _GroupDone and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, _GroupDone, '_GroupDone', 1)  #612 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #612 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_55[0]  #612 (line in Coconut source)
                            if not _coconut_match_kwargs:  #612 (line in Coconut source)
                                _coconut_match_check_8 = True  #612 (line in Coconut source)
                if _coconut_match_check_8:  #612 (line in Coconut source)
                    self = _coconut_match_set_name_self  #612 (line in Coconut source)
                    path = _coconut_match_set_name_path  #612 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(self.format(self.formatter.formatterGroupDone(path)), pure(False))  #612 (line in Coconut source)

            if not _coconut_match_check_8:  #613 (line in Coconut source)
                if TYPE_CHECKING:  #613 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #613 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #613 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #613 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_sentinel  #613 (line in Coconut source)
                    self = _coconut_sentinel  #613 (line in Coconut source)
                    i = _coconut_sentinel  #613 (line in Coconut source)
                    example = _coconut_sentinel  #613 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #613 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #613 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #613 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #613 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_56  #613 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_57  #613 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_58  #613 (line in Coconut source)
                    if not _coconut_match_kwargs:  #613 (line in Coconut source)
                        _coconut_match_check_8 = True  #613 (line in Coconut source)
                if _coconut_match_check_8:  #613 (line in Coconut source)
                    self = _coconut_match_set_name_self  #613 (line in Coconut source)
                    i = _coconut_match_set_name_i  #613 (line in Coconut source)
                    example = _coconut_match_set_name_example  #613 (line in Coconut source)

                    return _coconut_tail_call_of(self.example)(i, example)  #613 (line in Coconut source)


            if _coconut_match_check_8 is False:  #608 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def step:', _coconut_match_args, _coconut_match_kwargs)  #608 (line in Coconut source)




    @do  #615 (line in Coconut source)
    async def example(self, i: int, step: T.Any) -> IO[bool]:  #616 (line in Coconut source)
        path, item, cleanups = step  #617 (line in Coconut source)
        await self.format(self.formatter.formatterItemStarted(path))  #618 (line in Coconut source)
        ran: _Timed = await (wait(self.jobs[i]) if i in self.jobs else _timed(item.itemExample(self.params, _no_hook)))  #619 (line in Coconut source)
        seconds, result = await foldM(_coconut_partial(_clean_up, self.fail_fast), ran, cleanups)  #620 (line in Coconut source)
        done = _F.Item(item.itemLocation, seconds, result.resultInfo, _located(item, result.resultStatus))  #621 (line in Coconut source)
        await modifyIORef(self.format_config.results, (_coconut_complex_partial(_coconut.operator.add, {1: ((path, done),)}, 2, ())))  #622 (line in Coconut source)
        await self.format(self.formatter.formatterItemDone(path, done))  #623 (line in Coconut source)
        return pure(self.fail_fast and (isinstance)(result.resultStatus, Failure))  #624 (line in Coconut source)


    @_coconut_tco  #626 (line in Coconut source)
    def all(self, steps: T.List[_Step]) -> IO[T.Any]:  #626 (line in Coconut source)
        """Does all of the steps, until one says to stop."""  #627 (line in Coconut source)
        return _coconut_tail_call_of(loopM)(lambda i: pure(Right(())) if i == len(steps) else (  #628 (line in Coconut source)
            (fmap)(lambda stop: Right(()) if stop else Left(i + 1), self.step(i, steps[i]))), 0)  #629 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter', 'format_config', 'params', 'fail_fast', 'jobs'))  #628 (line in Coconut source)

@do  #633 (line in Coconut source)
async def runSpecForest(forest: Forest, config: Config) -> IO[T.List[(_coconut.typing.Tuple[Path, _F.Item])]]:  #634 (line in Coconut source)
    """
    runSpecForest :: [SpecTree ()] -> Config -> IO SpecResult
    """  #637 (line in Coconut source)
    seed = (await IO(lambda: _random.randrange(2**31)) if (__coconut_none_coalesce_0__ := next(iter(config.configSeed), None)) is None else __coconut_none_coalesce_0__)  #638 (line in Coconut source)
    steps = _forest_steps((), (), _prepare(config, seed, forest))  #639 (line in Coconut source)
    examples = {i: step for i, step in enumerate(steps) if (isinstance)(step, _Example)}  #640 (line in Coconut source)
    if config.configFailOnEmpty and not examples and _items(forest):  #641 (line in Coconut source)
        await IO(lambda: _sys.stderr.write("all spec items have been filtered; failing due to --fail-on=empty\n"))  #642 (line in Coconut source)
        await exitFailure  #643 (line in Coconut source)
    results: T.Any = await newIORef(())  #644 (line in Coconut source)
    format_config = await IO(lambda: _format_config(config, seed, len(examples), results))  #645 (line in Coconut source)
    formatter = next(iter(config.configFormatter), checks)  #646 (line in Coconut source)
    params = _params(config, seed)  #647 (line in Coconut source)
    sem = await newQSem(max(1, next(iter(config.configConcurrentJobs), _os.cpu_count() or 1)))  #648 (line in Coconut source)
    parallel = {i: step for i, step in examples.items() if step.item.itemIsParallelizable == Just(True)}  #649 (line in Coconut source)
    started = {i: await _start_job(sem, params, step) for i, step in parallel.items()}  #650 (line in Coconut source)
    run = _Run(formatter, format_config, params, config.configFailFast, started)  #651 (line in Coconut source)
    await run.format(formatter.formatterStarted)  #652 (line in Coconut source)
    await ((finally_)((finally_)(run.all(steps), cancelMany(started.values())), run.format(formatter.formatterDone)))  #653 (line in Coconut source)
    finished = await readIORef(results)  #654 (line in Coconut source)
    failed = [path for path, item in finished if (isinstance)(item.itemResult, Failure)]  #655 (line in Coconut source)
    await mapM_(lambda path: IO(lambda: _write_report(path, _Report(seed, failed))), config.configFailureReport)  #656 (line in Coconut source)
    return pure(list(finished))  #657 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSpecForest)  #633 (line in Coconut source)


def _summary(results: _coconut.typing.Iterable[(_coconut.typing.Tuple[Path, _F.Item])]) -> Summary:  #660 (line in Coconut source)
    _coconut_where_items_0 = [item for _, item in results]  #662 (line in Coconut source)


    return Summary(len(_coconut_where_items_0), len([item for item in _coconut_where_items_0 if (isinstance)(item.itemResult, Failure)]))  #661 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summary)  #660 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def evalSpec(spec: Spec) -> IO[Forest]:  #665 (line in Coconut source)
    """
    evalSpec :: Config -> SpecWith a -> IO (Config, [SpecTree a])
    -- (without the config, which a Spec can't change here)
    """  #669 (line in Coconut source)
    if TYPE_CHECKING:  #670 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(forest) for [_coconut_wildcard, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #670 (line in Coconut source)
    else:  #670 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #670 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #670 (line in Coconut source)
            _coconut_match_check_9 = False  #670 (line in Coconut source)
            if TYPE_CHECKING:  #670 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #670 (line in Coconut source)
                forest = _coconut_sentinel  #670 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #670 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #670 (line in Coconut source)
            if _coconut_match_args_len == 1:  #670 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #670 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2):  #670 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_match_temp_59[1]  #670 (line in Coconut source)
                    if not _coconut_match_kwargs:  #670 (line in Coconut source)
                        _coconut_match_check_9 = True  #670 (line in Coconut source)
            if _coconut_match_check_9:  #670 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #670 (line in Coconut source)
            if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #670 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'spec.runSpecM |> fmap$(def ((_, forest)) => forest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #670 (line in Coconut source)
            if _coconut_match_check_9 is False:  #670 (line in Coconut source)
                raise _coconut_FunctionMatchError('spec.runSpecM |> fmap$(def ((_, forest)) => forest)', _coconut_match_args, _coconut_match_kwargs)  #670 (line in Coconut source)
            return forest  #670 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(forest) for [_coconut_wildcard, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), spec.runSpecM)  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalSpec)  #665 (line in Coconut source)


@_coconut_tco  #673 (line in Coconut source)
def runSpec(spec: Spec, config: Config=defaultConfig) -> IO[Summary]:  #673 (line in Coconut source)
    """
    runSpec :: Spec -> Config -> IO Summary
    -- without reading any options
    """  #677 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_summary, (bind)(evalSpec(spec), (lambda forest: runSpecForest(forest, config))))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSpec)  #673 (line in Coconut source)


@do  #681 (line in Coconut source)
async def hspecWithResult(defaults: Config, spec: Spec) -> IO[Summary]:  #682 (line in Coconut source)
    """
    hspecWithResult :: Config -> Spec -> IO Summary
    """  #685 (line in Coconut source)
    args = await getArgs  #686 (line in Coconut source)
    config = await readConfig(defaults, args)  #687 (line in Coconut source)
    report = nothing if not config.configRerun else await IO(  #688 (line in Coconut source)
        lambda: next((_read_report(path) for path in config.configFailureReport), nothing))  #689 (line in Coconut source)
    forest = await evalSpec(spec)  #691 (line in Coconut source)
    results = await withArgs([], runSpecForest(forest, _apply_report(report, config)))  #692 (line in Coconut source)
    summary = _summary(results)  #693 (line in Coconut source)
    had_failed = any((r.paths for r in report))  #694 (line in Coconut source)
    return hspecWithResult(defaults, spec) if config.configRerunAllOnSuccess and had_failed and isSuccess(summary) else (  #695 (line in Coconut source)
        pure(summary))  #696 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecWithResult)  #681 (line in Coconut source)


@_coconut_tco  #700 (line in Coconut source)
def hspecResult(spec: Spec) -> IO[Summary]:  #700 (line in Coconut source)
    """
    hspecResult :: Spec -> IO Summary
    """  #703 (line in Coconut source)
    return _coconut_tail_call_of(hspecWithResult)(defaultConfig, spec)  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecResult)  #700 (line in Coconut source)


@_coconut_tco  #707 (line in Coconut source)
def hspecWith(config: Config, spec: Spec) -> IO[Unit]:  #707 (line in Coconut source)
    """
    hspecWith :: Config -> Spec -> IO ()
    """  #710 (line in Coconut source)
    return _coconut_tail_call_of((bind))(hspecWithResult(config, spec), evaluateSummary)  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspecWith)  #707 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def hspec(spec: Spec) -> IO[Unit]:  #714 (line in Coconut source)
    """
    hspec :: Spec -> IO ()
    -- runs a spec, shows the results, and exits with status 1 if anything failed
    """  #718 (line in Coconut source)
    return _coconut_tail_call_of(hspecWith)(defaultConfig, spec)  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hspec)  #714 (line in Coconut source)


__all__ = [  #722 (line in Coconut source)
    "readConfig",  #723 (line in Coconut source)
    "runSpecForest",  #724 (line in Coconut source)
    "hspecWithResult",  #725 (line in Coconut source)
    "hspec",  #726 (line in Coconut source)
    "runSpec",  #727 (line in Coconut source)
    "Summary",  #728 (line in Coconut source)
    "isSuccess",  #729 (line in Coconut source)
    "evaluateSummary",  #730 (line in Coconut source)
    "Config",  #731 (line in Coconut source)
    "defaultConfig",  #732 (line in Coconut source)
    "configAddFilter",  #733 (line in Coconut source)
    "filterPredicate",  #734 (line in Coconut source)
    "evalSpec",  #735 (line in Coconut source)
    "hspecResult",  #736 (line in Coconut source)
    "hspecWith"]  #737 (line in Coconut source)
