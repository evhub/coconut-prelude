#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe52e9a7f

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.base.deriving import Bounded  #12 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Enum  #12 (line in Coconut source)
from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Statistics.Types import CL  #14 (line in Coconut source)
from prelude.Statistics.Types import ConfInt  #14 (line in Coconut source)
from prelude.Statistics.Types import Estimate  #14 (line in Coconut source)
from prelude.Statistics.Types import cl95  #14 (line in Coconut source)


if TYPE_CHECKING:  #17 (line in Coconut source)
    Estimated = _coconut.TypeAliasType("Estimated", 'Estimate[ConfInt[float], float]')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Estimated = _coconut_type_alias('Estimated', 'Estimate[ConfInt[float], float]', _coconut.globals())  #17 (line in Coconut source)



@deriving(Ord, Bounded, Enum, Read)  #20 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Verbosity'))  #21 (line in Coconut source)
class _coconut_union_Verbosity(_coconut.union_base):  #21 (line in Coconut source)
    """
    data Verbosity = Quiet | Normal | Verbose
    """  #24 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Quiet], _coconut.typing.Type[Normal], _coconut.typing.Type[Verbose]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Verbosity]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('Quiet', 'Normal', 'Verbose')  #21 (line in Coconut source)
class Quiet(_coconut_union_Verbosity, _coconut.collections.namedtuple("Quiet", ()), _coconut.union_variant):  #25 (line in Coconut source)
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

class Normal(_coconut_union_Verbosity, _coconut.collections.namedtuple("Normal", ()), _coconut.union_variant):  #26 (line in Coconut source)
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

class Verbose(_coconut_union_Verbosity, _coconut.collections.namedtuple("Verbose", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)



if TYPE_CHECKING:  #21 (line in Coconut source)
    Verbosity = Quiet | Normal | Verbose  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_Verbosity.__union_variants__ = (Quiet, Normal, Verbose)  #21 (line in Coconut source)
    _coconut_union_Verbosity.__union__ = _coconut_union_Verbosity  #21 (line in Coconut source)
    Verbosity = _coconut_union_Verbosity  #21 (line in Coconut source)

class Config(_coconut.typing.NamedTuple("Config", [("confInterval", 'CL[float]'), ("timeLimit", 'float'), ("resamples", 'int'), ("regressions", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])]'), ("rawDataFile", 'Maybe[str]'), ("reportFile", 'Maybe[str]'), ("csvFile", 'Maybe[str]'), ("jsonFile", 'Maybe[str]'), ("junitFile", 'Maybe[str]'), ("verbosity", 'Verbosity'), ("template", 'str')])):  #30 (line in Coconut source)
    """
    data Config = Config
      { confInterval :: CL Double, timeLimit :: Double, resamples :: Int
      , regressions :: [([String], String)]
      , rawDataFile, reportFile, csvFile, jsonFile, junitFile :: Maybe FilePath
      , verbosity :: Verbosity, template :: FilePath }
    -- timeLimit is for how long to run each benchmark, in seconds, and
    --  resamples is how many samples the bootstrap makes. A regression is what
    --  to find the coefficients of, and what of: (["iters"], "allocated")
    """  #52 (line in Coconut source)


    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('confInterval', 'timeLimit', 'resamples', 'regressions', 'rawDataFile', 'reportFile', 'csvFile', 'jsonFile', 'junitFile', 'verbosity', 'template')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        confInterval: CL[float]  #30 (line in Coconut source)
        timeLimit: float  #30 (line in Coconut source)
        resamples: int  #30 (line in Coconut source)
        regressions: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])]  #30 (line in Coconut source)
        rawDataFile: Maybe[str]  #30 (line in Coconut source)
        reportFile: Maybe[str]  #30 (line in Coconut source)
        csvFile: Maybe[str]  #30 (line in Coconut source)
        jsonFile: Maybe[str]  #30 (line in Coconut source)
        junitFile: Maybe[str]  #30 (line in Coconut source)
        verbosity: Verbosity  #30 (line in Coconut source)
        template: str  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confInterval, timeLimit, resamples, regressions, rawDataFile, reportFile, csvFile, jsonFile, junitFile, verbosity, template,) = _coconut.data_field_getters(11)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    def __new__(cls,  #30 (line in Coconut source)
        confInterval: CL[float]=cl95,  #31 (line in Coconut source)
        timeLimit: float=5,  #32 (line in Coconut source)
        resamples: int=1000,  #33 (line in Coconut source)
        regressions: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])]=(),  #34 (line in Coconut source)
        rawDataFile: Maybe[str]=nothing,  #35 (line in Coconut source)
        reportFile: Maybe[str]=nothing,  #36 (line in Coconut source)
        csvFile: Maybe[str]=nothing,  #37 (line in Coconut source)
        jsonFile: Maybe[str]=nothing,  #38 (line in Coconut source)
        junitFile: Maybe[str]=nothing,  #39 (line in Coconut source)
        verbosity: Verbosity=Normal(),  #40 (line in Coconut source)
        template: str="default"):  #41 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (confInterval, timeLimit, resamples, regressions, rawDataFile, reportFile, csvFile, jsonFile, junitFile, verbosity, template))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #30 (line in Coconut source)
        _field_defaults = {"confInterval": __new__.__defaults__[0], "timeLimit": __new__.__defaults__[1], "resamples": __new__.__defaults__[2], "regressions": __new__.__defaults__[3], "rawDataFile": __new__.__defaults__[4], "reportFile": __new__.__defaults__[5], "csvFile": __new__.__defaults__[6], "jsonFile": __new__.__defaults__[7], "junitFile": __new__.__defaults__[8], "verbosity": __new__.__defaults__[9], "template": __new__.__defaults__[10]}  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confInterval', 'timeLimit', 'resamples', 'regressions', 'rawDataFile', 'reportFile', 'csvFile', 'jsonFile', 'junitFile', 'verbosity', 'template'))  #30 (line in Coconut source)

@deriving(Read)  #55 (line in Coconut source)
class Outliers(_coconut.typing.NamedTuple("Outliers", [("samplesSeen", 'int'), ("lowSevere", 'int'), ("lowMild", 'int'), ("highMild", 'int'), ("highSevere", 'int')])):  #56 (line in Coconut source)
    """
    data Outliers = Outliers {samplesSeen, lowSevere, lowMild, highMild, highSevere :: Int64}
    -- how many samples are further from the middle half of them than 1.5
    --  times its size (mild), or 3 times (severe)
    """  #61 (line in Coconut source)

    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('samplesSeen', 'lowSevere', 'lowMild', 'highMild', 'highSevere')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        samplesSeen: int  #56 (line in Coconut source)
        lowSevere: int  #56 (line in Coconut source)
        lowMild: int  #56 (line in Coconut source)
        highMild: int  #56 (line in Coconut source)
        highSevere: int  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (samplesSeen, lowSevere, lowMild, highMild, highSevere,) = _coconut.data_field_getters(5)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    def __new__(cls, samplesSeen: int=0, lowSevere: int=0, lowMild: int=0, highMild: int=0, highSevere: int=0):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (samplesSeen, lowSevere, lowMild, highMild, highSevere))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #56 (line in Coconut source)
        _field_defaults = {"samplesSeen": __new__.__defaults__[0], "lowSevere": __new__.__defaults__[1], "lowMild": __new__.__defaults__[2], "highMild": __new__.__defaults__[3], "highSevere": __new__.__defaults__[4]}  #56 (line in Coconut source)

    @_coconut_tco  #63 (line in Coconut source)
    def __mappend__(self, other: Outliers) -> Outliers:  #63 (line in Coconut source)
        return _coconut_tail_call_of(Outliers)(*[x + y for x, y in zip(self, other)])  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __mempty__() -> Outliers:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Outliers)()  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('samplesSeen', 'lowSevere', 'lowMild', 'highMild', 'highSevere'))  #66 (line in Coconut source)

@deriving(Ord, Read)  #69 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('OutlierEffect'))  #70 (line in Coconut source)
class _coconut_union_OutlierEffect(_coconut.union_base):  #70 (line in Coconut source)
    """
    data OutlierEffect = Unaffected | Slight | Moderate | Severe
    -- how much of the variance is because of outliers: less than 1%, 10%,
    --  50%, or more, for which the measurements are useless
    """  #75 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unaffected], _coconut.typing.Type[Slight], _coconut.typing.Type[Moderate], _coconut.typing.Type[Severe]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OutlierEffect]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('Unaffected', 'Slight', 'Moderate', 'Severe')  #70 (line in Coconut source)
class Unaffected(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Unaffected", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

class Slight(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Slight", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class Moderate(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Moderate", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class Severe(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Severe", ()), _coconut.union_variant):  #79 (line in Coconut source)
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



if TYPE_CHECKING:  #70 (line in Coconut source)
    OutlierEffect = Unaffected | Slight | Moderate | Severe  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_OutlierEffect.__union_variants__ = (Unaffected, Slight, Moderate, Severe)  #70 (line in Coconut source)
    _coconut_union_OutlierEffect.__union__ = _coconut_union_OutlierEffect  #70 (line in Coconut source)
    OutlierEffect = _coconut_union_OutlierEffect  #70 (line in Coconut source)

@deriving(Read)  #82 (line in Coconut source)
class OutlierVariance(_coconut.typing.NamedTuple("OutlierVariance", [("ovEffect", 'OutlierEffect'), ("ovDesc", 'str'), ("ovFraction", 'float')])):  #83 (line in Coconut source)
    """
    data OutlierVariance = OutlierVariance {ovEffect :: OutlierEffect, ovDesc :: String, ovFraction :: Double}
    """  #86 (line in Coconut source)


    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('ovEffect', 'ovDesc', 'ovFraction')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        ovEffect: OutlierEffect  #83 (line in Coconut source)
        ovDesc: str  #83 (line in Coconut source)
        ovFraction: float  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ovEffect, ovDesc, ovFraction,) = _coconut.data_field_getters(3)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ovEffect', 'ovDesc', 'ovFraction'))  #83 (line in Coconut source)

class Regression(_coconut.typing.NamedTuple("Regression", [("regResponder", 'str'), ("regCoeffs", 'T.Mapping[str, Estimated]'), ("regRSquare", 'Estimated')])):  #89 (line in Coconut source)
    """
    data Regression = Regression
      { regResponder :: String, regCoeffs :: Map String (Estimate ConfInt Double)
      , regRSquare :: Estimate ConfInt Double }
    -- regCoeffs also has "y", for the constant term
    """  #95 (line in Coconut source)


    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('regResponder', 'regCoeffs', 'regRSquare')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        regResponder: str  #89 (line in Coconut source)
        regCoeffs: T.Mapping[str, Estimated]  #89 (line in Coconut source)
        regRSquare: Estimated  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (regResponder, regCoeffs, regRSquare,) = _coconut.data_field_getters(3)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('regResponder', 'regCoeffs', 'regRSquare'))  #89 (line in Coconut source)

class SampleAnalysis(_coconut.typing.NamedTuple("SampleAnalysis", [("anRegress", 'T.List[Regression]'), ("anMean", 'Estimated'), ("anStdDev", 'Estimated'), ("anOutlierVar", 'OutlierVariance')])):  #98 (line in Coconut source)
    """
    data SampleAnalysis = SampleAnalysis
      { anRegress :: [Regression], anMean, anStdDev :: Estimate ConfInt Double
      , anOutlierVar :: OutlierVariance }
    """  #105 (line in Coconut source)


    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('anRegress', 'anMean', 'anStdDev', 'anOutlierVar')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        anRegress: T.List[Regression]  #98 (line in Coconut source)
        anMean: Estimated  #98 (line in Coconut source)
        anStdDev: Estimated  #98 (line in Coconut source)
        anOutlierVar: OutlierVariance  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anRegress, anMean, anStdDev, anOutlierVar,) = _coconut.data_field_getters(4)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anRegress', 'anMean', 'anStdDev', 'anOutlierVar'))  #98 (line in Coconut source)

@deriving(Read)  #108 (line in Coconut source)
class KDE(_coconut.typing.NamedTuple("KDE", [("kdeType", 'str'), ("kdeValues", 'T.List[float]'), ("kdePDF", 'T.List[float]')])):  #109 (line in Coconut source)
    """
    data KDE = KDE {kdeType :: String, kdeValues, kdePDF :: Vector Double}
    -- points of an estimate of the distribution
    """  #113 (line in Coconut source)


    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('kdeType', 'kdeValues', 'kdePDF')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        kdeType: str  #109 (line in Coconut source)
        kdeValues: T.List[float]  #109 (line in Coconut source)
        kdePDF: T.List[float]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kdeType, kdeValues, kdePDF,) = _coconut.data_field_getters(3)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kdeType', 'kdeValues', 'kdePDF'))  #109 (line in Coconut source)

class Report(_coconut.typing.NamedTuple("Report", [("reportNumber", 'int'), ("reportName", 'str'), ("reportKeys", 'T.List[str]'), ("reportMeasured", 'T.List[Measured]'), ("reportAnalysis", 'SampleAnalysis'), ("reportOutliers", 'Outliers'), ("reportKDEs", 'T.List[KDE]')])):  #116 (line in Coconut source)
    """
    data Report = Report
      { reportNumber :: Int, reportName :: String, reportKeys :: [String]
      , reportMeasured :: Vector Measured, reportAnalysis :: SampleAnalysis
      , reportOutliers :: Outliers, reportKDEs :: [KDE] }
    """  #130 (line in Coconut source)


    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('reportNumber', 'reportName', 'reportKeys', 'reportMeasured', 'reportAnalysis', 'reportOutliers', 'reportKDEs')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        reportNumber: int  #116 (line in Coconut source)
        reportName: str  #116 (line in Coconut source)
        reportKeys: T.List[str]  #116 (line in Coconut source)
        reportMeasured: T.List[Measured]  #116 (line in Coconut source)
        reportAnalysis: SampleAnalysis  #116 (line in Coconut source)
        reportOutliers: Outliers  #116 (line in Coconut source)
        reportKDEs: T.List[KDE]  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reportNumber, reportName, reportKeys, reportMeasured, reportAnalysis, reportOutliers, reportKDEs,) = _coconut.data_field_getters(7)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reportNumber', 'reportName', 'reportKeys', 'reportMeasured', 'reportAnalysis', 'reportOutliers', 'reportKDEs'))  #116 (line in Coconut source)

class _coconut_union_DataRecord(_coconut.union_base):  #133 (line in Coconut source)
    """
    data DataRecord = Measurement Int String (Vector Measured) | Analysed Report
    """  #136 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Measurement], _coconut.typing.Type[Analysed]], ...]]'  #133 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataRecord]]'  #133 (line in Coconut source)
    else:  #133 (line in Coconut source)
        _coconut_union_variants = ('Measurement', 'Analysed')  #133 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DataRecord'))(_coconut_union_DataRecord)  #133 (line in Coconut source)
class Measurement(_coconut_union_DataRecord, _coconut.typing.NamedTuple("Measurement", [("number", 'int'), ("name", 'str'), ("measured", 'T.List[Measured]')]), _coconut.union_variant):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('number', 'name', 'measured')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        number: int  #137 (line in Coconut source)
        name: str  #137 (line in Coconut source)
        measured: T.List[Measured]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, name, measured,) = _coconut.data_field_getters(3)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'name', 'measured'))  #137 (line in Coconut source)
class Analysed(_coconut_union_DataRecord, _coconut.typing.NamedTuple("Analysed", [("report", 'Report')]), _coconut.union_variant):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('report',)  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        report: Report  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report',))  #138 (line in Coconut source)


if TYPE_CHECKING:  #133 (line in Coconut source)
    DataRecord = Measurement | Analysed  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    _coconut_union_DataRecord.__union_variants__ = (Measurement, Analysed)  #133 (line in Coconut source)
    _coconut_union_DataRecord.__union__ = _coconut_union_DataRecord  #133 (line in Coconut source)
    DataRecord = _coconut_union_DataRecord  #133 (line in Coconut source)

__all__ = [  #141 (line in Coconut source)
    "Bench",  #142 (line in Coconut source)
    "BenchGroup",  #143 (line in Coconut source)
    "Benchmark",  #144 (line in Coconut source)
    "Benchmarkable",  #145 (line in Coconut source)
    "Environment",  #146 (line in Coconut source)
    "Measured",  #147 (line in Coconut source)
    "addPrefix",  #148 (line in Coconut source)
    "bench",  #149 (line in Coconut source)
    "benchNames",  #150 (line in Coconut source)
    "bgroup",  #151 (line in Coconut source)
    "env",  #152 (line in Coconut source)
    "envWithCleanup",  #153 (line in Coconut source)
    "measure",  #154 (line in Coconut source)
    "measureAccessors",  #155 (line in Coconut source)
    "measureKeys",  #156 (line in Coconut source)
    "nf",  #157 (line in Coconut source)
    "nfAppIO",  #158 (line in Coconut source)
    "nfIO",  #159 (line in Coconut source)
    "perBatchEnv",  #160 (line in Coconut source)
    "perBatchEnvWithCleanup",  #161 (line in Coconut source)
    "perRunEnv",  #162 (line in Coconut source)
    "perRunEnvWithCleanup",  #163 (line in Coconut source)
    "rescale",  #164 (line in Coconut source)
    "toBenchmarkable",  #165 (line in Coconut source)
    "whnf",  #166 (line in Coconut source)
    "whnfAppIO",  #167 (line in Coconut source)
    "whnfIO",  #168 (line in Coconut source)
    "Verbosity",  #169 (line in Coconut source)
    "Config",  #170 (line in Coconut source)
    "Outliers",  #171 (line in Coconut source)
    "OutlierEffect",  #172 (line in Coconut source)
    "OutlierVariance",  #173 (line in Coconut source)
    "Regression",  #174 (line in Coconut source)
    "SampleAnalysis",  #175 (line in Coconut source)
    "KDE",  #176 (line in Coconut source)
    "Report",  #177 (line in Coconut source)
    "DataRecord",  #178 (line in Coconut source)
    "Estimated",  #179 (line in Coconut source)
    "Quiet",  #180 (line in Coconut source)
    "Normal",  #181 (line in Coconut source)
    "Verbose",  #182 (line in Coconut source)
    "Unaffected",  #183 (line in Coconut source)
    "Slight",  #184 (line in Coconut source)
    "Moderate",  #185 (line in Coconut source)
    "Severe",  #186 (line in Coconut source)
    "Measurement",  #187 (line in Coconut source)
    "Analysed"]  #188 (line in Coconut source)
