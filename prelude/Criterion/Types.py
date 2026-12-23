#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae3c41db

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Criterion/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.Types: benchmarks, configurations, and reports.
"""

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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.Criterion.Measurement.Types import Bench  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import BenchGroup  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Benchmark  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Benchmarkable  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Environment  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Measured  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import addPrefix  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import bench  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import benchNames  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import bgroup  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import env  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import envWithCleanup  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import measure  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import measureAccessors  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import measureKeys  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import nf  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import nfAppIO  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import nfIO  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import perBatchEnv  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import perBatchEnvWithCleanup  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import perRunEnv  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import perRunEnvWithCleanup  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import rescale  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import toBenchmarkable  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import whnf  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import whnfAppIO  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import whnfIO  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Statistics.Types import CL  #13 (line in Coconut source)
from prelude.Statistics.Types import ConfInt  #13 (line in Coconut source)
from prelude.Statistics.Types import Estimate  #13 (line in Coconut source)
from prelude.Statistics.Types import cl95  #13 (line in Coconut source)
from prelude.util import deriving  #14 (line in Coconut source)


if TYPE_CHECKING:  #17 (line in Coconut source)
    Estimated = _coconut.TypeAliasType("Estimated", 'Estimate[ConfInt[float], float]')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Estimated = _coconut_type_alias('Estimated', 'Estimate[ConfInt[float], float]', _coconut.globals())  #17 (line in Coconut source)



class _coconut_union_Verbosity(_coconut.union_base):  #20 (line in Coconut source)
    """
    data Verbosity = Quiet | Normal | Verbose
    """  #23 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Quiet], _coconut.typing.Type[Normal], _coconut.typing.Type[Verbose]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Verbosity]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('Quiet', 'Normal', 'Verbose')  #20 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Verbosity'))(_coconut_union_Verbosity)  #20 (line in Coconut source)
class Quiet(_coconut_union_Verbosity, _coconut.collections.namedtuple("Quiet", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class Normal(_coconut_union_Verbosity, _coconut.collections.namedtuple("Normal", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class Verbose(_coconut_union_Verbosity, _coconut.collections.namedtuple("Verbose", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)



if TYPE_CHECKING:  #20 (line in Coconut source)
    Verbosity = Quiet | Normal | Verbose  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_Verbosity.__union_variants__ = (Quiet, Normal, Verbose)  #20 (line in Coconut source)
    _coconut_union_Verbosity.__union__ = _coconut_union_Verbosity  #20 (line in Coconut source)
    Verbosity = _coconut_union_Verbosity  #20 (line in Coconut source)

deriving("Ord", "Bounded", "Enum", "Read")(Verbosity)  #29 (line in Coconut source)


class Config(_coconut.typing.NamedTuple("Config", [("confInterval", 'CL[float]'), ("timeLimit", 'float'), ("resamples", 'int'), ("regressions", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])]'), ("rawDataFile", 'Maybe[str]'), ("reportFile", 'Maybe[str]'), ("csvFile", 'Maybe[str]'), ("jsonFile", 'Maybe[str]'), ("junitFile", 'Maybe[str]'), ("verbosity", 'Verbosity'), ("template", 'str')])):  #32 (line in Coconut source)
    """
    data Config = Config
      { confInterval :: CL Double, timeLimit :: Double, resamples :: Int
      , regressions :: [([String], String)]
      , rawDataFile, reportFile, csvFile, jsonFile, junitFile :: Maybe FilePath
      , verbosity :: Verbosity, template :: FilePath }
    -- timeLimit is for how long to run each benchmark, in seconds, and
    --  resamples is how many samples the bootstrap makes. A regression is what
    --  to find the coefficients of, and what of: (["iters"], "allocated")
    """  #54 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('confInterval', 'timeLimit', 'resamples', 'regressions', 'rawDataFile', 'reportFile', 'csvFile', 'jsonFile', 'junitFile', 'verbosity', 'template')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        confInterval: CL[float]  #32 (line in Coconut source)
        timeLimit: float  #32 (line in Coconut source)
        resamples: int  #32 (line in Coconut source)
        regressions: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])]  #32 (line in Coconut source)
        rawDataFile: Maybe[str]  #32 (line in Coconut source)
        reportFile: Maybe[str]  #32 (line in Coconut source)
        csvFile: Maybe[str]  #32 (line in Coconut source)
        jsonFile: Maybe[str]  #32 (line in Coconut source)
        junitFile: Maybe[str]  #32 (line in Coconut source)
        verbosity: Verbosity  #32 (line in Coconut source)
        template: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confInterval, timeLimit, resamples, regressions, rawDataFile, reportFile, csvFile, jsonFile, junitFile, verbosity, template,) = _coconut.data_field_getters(11)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    def __new__(cls,  #32 (line in Coconut source)
        confInterval: CL[float]=cl95,  #33 (line in Coconut source)
        timeLimit: float=5,  #34 (line in Coconut source)
        resamples: int=1000,  #35 (line in Coconut source)
        regressions: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])]=(),  #36 (line in Coconut source)
        rawDataFile: Maybe[str]=nothing,  #37 (line in Coconut source)
        reportFile: Maybe[str]=nothing,  #38 (line in Coconut source)
        csvFile: Maybe[str]=nothing,  #39 (line in Coconut source)
        jsonFile: Maybe[str]=nothing,  #40 (line in Coconut source)
        junitFile: Maybe[str]=nothing,  #41 (line in Coconut source)
        verbosity: Verbosity=Normal(),  #42 (line in Coconut source)
        template: str="default"):  #43 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (confInterval, timeLimit, resamples, regressions, rawDataFile, reportFile, csvFile, jsonFile, junitFile, verbosity, template))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #32 (line in Coconut source)
        _field_defaults = {"confInterval": __new__.__defaults__[0], "timeLimit": __new__.__defaults__[1], "resamples": __new__.__defaults__[2], "regressions": __new__.__defaults__[3], "rawDataFile": __new__.__defaults__[4], "reportFile": __new__.__defaults__[5], "csvFile": __new__.__defaults__[6], "jsonFile": __new__.__defaults__[7], "junitFile": __new__.__defaults__[8], "verbosity": __new__.__defaults__[9], "template": __new__.__defaults__[10]}  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confInterval', 'timeLimit', 'resamples', 'regressions', 'rawDataFile', 'reportFile', 'csvFile', 'jsonFile', 'junitFile', 'verbosity', 'template'))  #32 (line in Coconut source)

class Outliers(_coconut.typing.NamedTuple("Outliers", [("samplesSeen", 'int'), ("lowSevere", 'int'), ("lowMild", 'int'), ("highMild", 'int'), ("highSevere", 'int')])):  #57 (line in Coconut source)
    """
    data Outliers = Outliers {samplesSeen, lowSevere, lowMild, highMild, highSevere :: Int64}
    -- how many samples are further from the middle half of them than 1.5
    --  times its size (mild), or 3 times (severe)
    """  #62 (line in Coconut source)

    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('samplesSeen', 'lowSevere', 'lowMild', 'highMild', 'highSevere')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        samplesSeen: int  #57 (line in Coconut source)
        lowSevere: int  #57 (line in Coconut source)
        lowMild: int  #57 (line in Coconut source)
        highMild: int  #57 (line in Coconut source)
        highSevere: int  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (samplesSeen, lowSevere, lowMild, highMild, highSevere,) = _coconut.data_field_getters(5)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    def __new__(cls, samplesSeen: int=0, lowSevere: int=0, lowMild: int=0, highMild: int=0, highSevere: int=0):  #57 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (samplesSeen, lowSevere, lowMild, highMild, highSevere))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #57 (line in Coconut source)
        _field_defaults = {"samplesSeen": __new__.__defaults__[0], "lowSevere": __new__.__defaults__[1], "lowMild": __new__.__defaults__[2], "highMild": __new__.__defaults__[3], "highSevere": __new__.__defaults__[4]}  #57 (line in Coconut source)

    def __mappend__(self, other: Outliers) -> Outliers:  #64 (line in Coconut source)
        return Outliers(*[x + y for x, y in zip(self, other)])  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __mempty__() -> Outliers:  #67 (line in Coconut source)
        return Outliers()  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('samplesSeen', 'lowSevere', 'lowMild', 'highMild', 'highSevere'))  #67 (line in Coconut source)

deriving("Read")(Outliers)  #70 (line in Coconut source)


class _coconut_union_OutlierEffect(_coconut.union_base):  #73 (line in Coconut source)
    """
    data OutlierEffect = Unaffected | Slight | Moderate | Severe
    -- how much of the variance is because of outliers: less than 1%, 10%,
    --  50%, or more, for which the measurements are useless
    """  #78 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unaffected], _coconut.typing.Type[Slight], _coconut.typing.Type[Moderate], _coconut.typing.Type[Severe]], ...]]'  #73 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OutlierEffect]]'  #73 (line in Coconut source)
    else:  #73 (line in Coconut source)
        _coconut_union_variants = ('Unaffected', 'Slight', 'Moderate', 'Severe')  #73 (line in Coconut source)
_coconut.class_named(_coconut_py_str('OutlierEffect'))(_coconut_union_OutlierEffect)  #73 (line in Coconut source)
class Unaffected(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Unaffected", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

class Slight(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Slight", ()), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ()  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

class Moderate(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Moderate", ()), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ()  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)

class Severe(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Severe", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)



if TYPE_CHECKING:  #73 (line in Coconut source)
    OutlierEffect = Unaffected | Slight | Moderate | Severe  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _coconut_union_OutlierEffect.__union_variants__ = (Unaffected, Slight, Moderate, Severe)  #73 (line in Coconut source)
    _coconut_union_OutlierEffect.__union__ = _coconut_union_OutlierEffect  #73 (line in Coconut source)
    OutlierEffect = _coconut_union_OutlierEffect  #73 (line in Coconut source)

deriving("Ord", "Read")(OutlierEffect)  #85 (line in Coconut source)


class OutlierVariance(_coconut.typing.NamedTuple("OutlierVariance", [("ovEffect", 'OutlierEffect'), ("ovDesc", 'str'), ("ovFraction", 'float')])):  #88 (line in Coconut source)
    """
    data OutlierVariance = OutlierVariance {ovEffect :: OutlierEffect, ovDesc :: String, ovFraction :: Double}
    """  #91 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('ovEffect', 'ovDesc', 'ovFraction')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        ovEffect: OutlierEffect  #88 (line in Coconut source)
        ovDesc: str  #88 (line in Coconut source)
        ovFraction: float  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ovEffect, ovDesc, ovFraction,) = _coconut.data_field_getters(3)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ovEffect', 'ovDesc', 'ovFraction'))  #88 (line in Coconut source)

deriving("Read")(OutlierVariance)  #94 (line in Coconut source)


class Regression(_coconut.typing.NamedTuple("Regression", [("regResponder", 'str'), ("regCoeffs", 'T.Mapping[str, Estimated]'), ("regRSquare", 'Estimated')])):  #97 (line in Coconut source)
    """
    data Regression = Regression
      { regResponder :: String, regCoeffs :: Map String (Estimate ConfInt Double)
      , regRSquare :: Estimate ConfInt Double }
    -- regCoeffs also has "y", for the constant term
    """  #103 (line in Coconut source)


    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('regResponder', 'regCoeffs', 'regRSquare')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        regResponder: str  #97 (line in Coconut source)
        regCoeffs: T.Mapping[str, Estimated]  #97 (line in Coconut source)
        regRSquare: Estimated  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (regResponder, regCoeffs, regRSquare,) = _coconut.data_field_getters(3)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('regResponder', 'regCoeffs', 'regRSquare'))  #97 (line in Coconut source)

class SampleAnalysis(_coconut.typing.NamedTuple("SampleAnalysis", [("anRegress", 'T.List[Regression]'), ("anMean", 'Estimated'), ("anStdDev", 'Estimated'), ("anOutlierVar", 'OutlierVariance')])):  #106 (line in Coconut source)
    """
    data SampleAnalysis = SampleAnalysis
      { anRegress :: [Regression], anMean, anStdDev :: Estimate ConfInt Double
      , anOutlierVar :: OutlierVariance }
    """  #113 (line in Coconut source)


    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('anRegress', 'anMean', 'anStdDev', 'anOutlierVar')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        anRegress: T.List[Regression]  #106 (line in Coconut source)
        anMean: Estimated  #106 (line in Coconut source)
        anStdDev: Estimated  #106 (line in Coconut source)
        anOutlierVar: OutlierVariance  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anRegress, anMean, anStdDev, anOutlierVar,) = _coconut.data_field_getters(4)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anRegress', 'anMean', 'anStdDev', 'anOutlierVar'))  #106 (line in Coconut source)

class KDE(_coconut.typing.NamedTuple("KDE", [("kdeType", 'str'), ("kdeValues", 'T.List[float]'), ("kdePDF", 'T.List[float]')])):  #116 (line in Coconut source)
    """
    data KDE = KDE {kdeType :: String, kdeValues, kdePDF :: Vector Double}
    -- points of an estimate of the distribution
    """  #120 (line in Coconut source)


    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('kdeType', 'kdeValues', 'kdePDF')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        kdeType: str  #116 (line in Coconut source)
        kdeValues: T.List[float]  #116 (line in Coconut source)
        kdePDF: T.List[float]  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kdeType, kdeValues, kdePDF,) = _coconut.data_field_getters(3)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kdeType', 'kdeValues', 'kdePDF'))  #116 (line in Coconut source)

deriving("Read")(KDE)  #123 (line in Coconut source)


class Report(_coconut.typing.NamedTuple("Report", [("reportNumber", 'int'), ("reportName", 'str'), ("reportKeys", 'T.List[str]'), ("reportMeasured", 'T.List[Measured]'), ("reportAnalysis", 'SampleAnalysis'), ("reportOutliers", 'Outliers'), ("reportKDEs", 'T.List[KDE]')])):  #126 (line in Coconut source)
    """
    data Report = Report
      { reportNumber :: Int, reportName :: String, reportKeys :: [String]
      , reportMeasured :: Vector Measured, reportAnalysis :: SampleAnalysis
      , reportOutliers :: Outliers, reportKDEs :: [KDE] }
    """  #140 (line in Coconut source)


    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('reportNumber', 'reportName', 'reportKeys', 'reportMeasured', 'reportAnalysis', 'reportOutliers', 'reportKDEs')  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        reportNumber: int  #126 (line in Coconut source)
        reportName: str  #126 (line in Coconut source)
        reportKeys: T.List[str]  #126 (line in Coconut source)
        reportMeasured: T.List[Measured]  #126 (line in Coconut source)
        reportAnalysis: SampleAnalysis  #126 (line in Coconut source)
        reportOutliers: Outliers  #126 (line in Coconut source)
        reportKDEs: T.List[KDE]  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reportNumber, reportName, reportKeys, reportMeasured, reportAnalysis, reportOutliers, reportKDEs,) = _coconut.data_field_getters(7)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reportNumber', 'reportName', 'reportKeys', 'reportMeasured', 'reportAnalysis', 'reportOutliers', 'reportKDEs'))  #126 (line in Coconut source)

class _coconut_union_DataRecord(_coconut.union_base):  #143 (line in Coconut source)
    """
    data DataRecord = Measurement Int String (Vector Measured) | Analysed Report
    """  #146 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    if TYPE_CHECKING:  #143 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Measurement], _coconut.typing.Type[Analysed]], ...]]'  #143 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataRecord]]'  #143 (line in Coconut source)
    else:  #143 (line in Coconut source)
        _coconut_union_variants = ('Measurement', 'Analysed')  #143 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DataRecord'))(_coconut_union_DataRecord)  #143 (line in Coconut source)
class Measurement(_coconut_union_DataRecord, _coconut.typing.NamedTuple("Measurement", [("number", 'int'), ("name", 'str'), ("measured", 'T.List[Measured]')]), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('number', 'name', 'measured')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        number: int  #147 (line in Coconut source)
        name: str  #147 (line in Coconut source)
        measured: T.List[Measured]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, name, measured,) = _coconut.data_field_getters(3)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'name', 'measured'))  #147 (line in Coconut source)
class Analysed(_coconut_union_DataRecord, _coconut.typing.NamedTuple("Analysed", [("report", 'Report')]), _coconut.union_variant):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('report',)  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        report: Report  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report,) = _coconut.data_field_getters(1)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report',))  #148 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    DataRecord = Measurement | Analysed  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    _coconut_union_DataRecord.__union_variants__ = (Measurement, Analysed)  #143 (line in Coconut source)
    _coconut_union_DataRecord.__union__ = _coconut_union_DataRecord  #143 (line in Coconut source)
    DataRecord = _coconut_union_DataRecord  #143 (line in Coconut source)

__all__ = [  #151 (line in Coconut source)
    "Bench",  #152 (line in Coconut source)
    "BenchGroup",  #153 (line in Coconut source)
    "Benchmark",  #154 (line in Coconut source)
    "Benchmarkable",  #155 (line in Coconut source)
    "Environment",  #156 (line in Coconut source)
    "Measured",  #157 (line in Coconut source)
    "addPrefix",  #158 (line in Coconut source)
    "bench",  #159 (line in Coconut source)
    "benchNames",  #160 (line in Coconut source)
    "bgroup",  #161 (line in Coconut source)
    "env",  #162 (line in Coconut source)
    "envWithCleanup",  #163 (line in Coconut source)
    "measure",  #164 (line in Coconut source)
    "measureAccessors",  #165 (line in Coconut source)
    "measureKeys",  #166 (line in Coconut source)
    "nf",  #167 (line in Coconut source)
    "nfAppIO",  #168 (line in Coconut source)
    "nfIO",  #169 (line in Coconut source)
    "perBatchEnv",  #170 (line in Coconut source)
    "perBatchEnvWithCleanup",  #171 (line in Coconut source)
    "perRunEnv",  #172 (line in Coconut source)
    "perRunEnvWithCleanup",  #173 (line in Coconut source)
    "rescale",  #174 (line in Coconut source)
    "toBenchmarkable",  #175 (line in Coconut source)
    "whnf",  #176 (line in Coconut source)
    "whnfAppIO",  #177 (line in Coconut source)
    "whnfIO",  #178 (line in Coconut source)
    "Verbosity",  #179 (line in Coconut source)
    "Config",  #180 (line in Coconut source)
    "Outliers",  #181 (line in Coconut source)
    "OutlierEffect",  #182 (line in Coconut source)
    "OutlierVariance",  #183 (line in Coconut source)
    "Regression",  #184 (line in Coconut source)
    "SampleAnalysis",  #185 (line in Coconut source)
    "KDE",  #186 (line in Coconut source)
    "Report",  #187 (line in Coconut source)
    "DataRecord",  #188 (line in Coconut source)
    "Estimated",  #189 (line in Coconut source)
    "Quiet",  #190 (line in Coconut source)
    "Normal",  #191 (line in Coconut source)
    "Verbose",  #192 (line in Coconut source)
    "Unaffected",  #193 (line in Coconut source)
    "Slight",  #194 (line in Coconut source)
    "Moderate",  #195 (line in Coconut source)
    "Severe",  #196 (line in Coconut source)
    "Measurement",  #197 (line in Coconut source)
    "Analysed"]  #198 (line in Coconut source)
