#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf30b5fb8

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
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

class Config(_coconut.NamedTuple("Config", [("confInterval", 'CL[float]'), ("timeLimit", 'float'), ("resamples", 'int'), ("regressions", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])]'), ("rawDataFile", 'Maybe[str]'), ("reportFile", 'Maybe[str]'), ("csvFile", 'Maybe[str]'), ("jsonFile", 'Maybe[str]'), ("junitFile", 'Maybe[str]'), ("verbosity", 'Verbosity'), ("template", 'str')])):  #30 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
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
class Outliers(_coconut.NamedTuple("Outliers", [("samplesSeen", 'int'), ("lowSevere", 'int'), ("lowMild", 'int'), ("highMild", 'int'), ("highSevere", 'int')])):  #56 (line in Coconut source)
    """
    data Outliers = Outliers {samplesSeen, lowSevere, lowMild, highMild, highSevere :: Int64}
    -- how many samples are further from the middle half of them than 1.5
    --  times its size (mild), or 3 times (severe)
    """  #67 (line in Coconut source)

    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('samplesSeen', 'lowSevere', 'lowMild', 'highMild', 'highSevere')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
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
    def __new__(cls,  #56 (line in Coconut source)
        samplesSeen: int=0,  #57 (line in Coconut source)
        lowSevere: int=0,  #58 (line in Coconut source)
        lowMild: int=0,  #59 (line in Coconut source)
        highMild: int=0,  #60 (line in Coconut source)
        highSevere: int=0):  #61 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (samplesSeen, lowSevere, lowMild, highMild, highSevere))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #56 (line in Coconut source)
        _field_defaults = {"samplesSeen": __new__.__defaults__[0], "lowSevere": __new__.__defaults__[1], "lowMild": __new__.__defaults__[2], "highMild": __new__.__defaults__[3], "highSevere": __new__.__defaults__[4]}  #56 (line in Coconut source)

    @_coconut_tco  #69 (line in Coconut source)
    def __mappend__(self, other: Outliers) -> Outliers:  #69 (line in Coconut source)
        return _coconut_tail_call_of(Outliers)(  #69 (line in Coconut source)
            *[x + y for x, y in zip(self, other)])  #70 (line in Coconut source)


    @staticmethod  #73 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def __mempty__() -> Outliers:  #74 (line in Coconut source)
        return _coconut_tail_call_of(Outliers)()  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('samplesSeen', 'lowSevere', 'lowMild', 'highMild', 'highSevere'))  #74 (line in Coconut source)

@deriving(Ord, Read)  #77 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('OutlierEffect'))  #78 (line in Coconut source)
class _coconut_union_OutlierEffect(_coconut.union_base):  #78 (line in Coconut source)
    """
    data OutlierEffect = Unaffected | Slight | Moderate | Severe
    -- how much of the variance is because of outliers: less than 1%, 10%,
    --  50%, or more, for which the measurements are useless
    """  #83 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unaffected], _coconut.typing.Type[Slight], _coconut.typing.Type[Moderate], _coconut.typing.Type[Severe]], ...]]'  #78 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OutlierEffect]]'  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        _coconut_union_variants = ('Unaffected', 'Slight', 'Moderate', 'Severe')  #78 (line in Coconut source)
class Unaffected(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Unaffected", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

class Slight(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Slight", ()), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ()  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)

class Moderate(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Moderate", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class Severe(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Severe", ()), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ()  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)



if TYPE_CHECKING:  #78 (line in Coconut source)
    OutlierEffect = Unaffected | Slight | Moderate | Severe  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _coconut_union_OutlierEffect.__union_variants__ = (Unaffected, Slight, Moderate, Severe)  #78 (line in Coconut source)
    _coconut_union_OutlierEffect.__union__ = _coconut_union_OutlierEffect  #78 (line in Coconut source)
    OutlierEffect = _coconut_union_OutlierEffect  #78 (line in Coconut source)

@deriving(Read)  #90 (line in Coconut source)
class OutlierVariance(_coconut.NamedTuple("OutlierVariance", [("ovEffect", 'OutlierEffect'), ("ovDesc", 'str'), ("ovFraction", 'float')])):  #91 (line in Coconut source)
    """
    data OutlierVariance = OutlierVariance {ovEffect :: OutlierEffect, ovDesc :: String, ovFraction :: Double}
    """  #94 (line in Coconut source)


    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('ovEffect', 'ovDesc', 'ovFraction')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        ovEffect: OutlierEffect  #91 (line in Coconut source)
        ovDesc: str  #91 (line in Coconut source)
        ovFraction: float  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ovEffect, ovDesc, ovFraction,) = _coconut.data_field_getters(3)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ovEffect', 'ovDesc', 'ovFraction'))  #91 (line in Coconut source)

class Regression(_coconut.NamedTuple("Regression", [("regResponder", 'str'), ("regCoeffs", 'T.Mapping[str, Estimated]'), ("regRSquare", 'Estimated')])):  #97 (line in Coconut source)
    """
    data Regression = Regression
      { regResponder :: String, regCoeffs :: Map String (Estimate ConfInt Double)
      , regRSquare :: Estimate ConfInt Double }
    -- regCoeffs also has "y", for the constant term
    """  #107 (line in Coconut source)


    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('regResponder', 'regCoeffs', 'regRSquare')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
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

class SampleAnalysis(_coconut.NamedTuple("SampleAnalysis", [("anRegress", 'T.List[Regression]'), ("anMean", 'Estimated'), ("anStdDev", 'Estimated'), ("anOutlierVar", 'OutlierVariance')])):  #110 (line in Coconut source)
    """
    data SampleAnalysis = SampleAnalysis
      { anRegress :: [Regression], anMean, anStdDev :: Estimate ConfInt Double
      , anOutlierVar :: OutlierVariance }
    """  #120 (line in Coconut source)


    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('anRegress', 'anMean', 'anStdDev', 'anOutlierVar')  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        anRegress: T.List[Regression]  #110 (line in Coconut source)
        anMean: Estimated  #110 (line in Coconut source)
        anStdDev: Estimated  #110 (line in Coconut source)
        anOutlierVar: OutlierVariance  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anRegress, anMean, anStdDev, anOutlierVar,) = _coconut.data_field_getters(4)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anRegress', 'anMean', 'anStdDev', 'anOutlierVar'))  #110 (line in Coconut source)

@deriving(Read)  #123 (line in Coconut source)
class KDE(_coconut.NamedTuple("KDE", [("kdeType", 'str'), ("kdeValues", 'T.List[float]'), ("kdePDF", 'T.List[float]')])):  #124 (line in Coconut source)
    """
    data KDE = KDE {kdeType :: String, kdeValues, kdePDF :: Vector Double}
    -- points of an estimate of the distribution
    """  #128 (line in Coconut source)


    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('kdeType', 'kdeValues', 'kdePDF')  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        kdeType: str  #124 (line in Coconut source)
        kdeValues: T.List[float]  #124 (line in Coconut source)
        kdePDF: T.List[float]  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kdeType, kdeValues, kdePDF,) = _coconut.data_field_getters(3)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kdeType', 'kdeValues', 'kdePDF'))  #124 (line in Coconut source)

class Report(_coconut.NamedTuple("Report", [("reportNumber", 'int'), ("reportName", 'str'), ("reportKeys", 'T.List[str]'), ("reportMeasured", 'T.List[Measured]'), ("reportAnalysis", 'SampleAnalysis'), ("reportOutliers", 'Outliers'), ("reportKDEs", 'T.List[KDE]')])):  #131 (line in Coconut source)
    """
    data Report = Report
      { reportNumber :: Int, reportName :: String, reportKeys :: [String]
      , reportMeasured :: Vector Measured, reportAnalysis :: SampleAnalysis
      , reportOutliers :: Outliers, reportKDEs :: [KDE] }
    """  #145 (line in Coconut source)


    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('reportNumber', 'reportName', 'reportKeys', 'reportMeasured', 'reportAnalysis', 'reportOutliers', 'reportKDEs')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        reportNumber: int  #131 (line in Coconut source)
        reportName: str  #131 (line in Coconut source)
        reportKeys: T.List[str]  #131 (line in Coconut source)
        reportMeasured: T.List[Measured]  #131 (line in Coconut source)
        reportAnalysis: SampleAnalysis  #131 (line in Coconut source)
        reportOutliers: Outliers  #131 (line in Coconut source)
        reportKDEs: T.List[KDE]  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reportNumber, reportName, reportKeys, reportMeasured, reportAnalysis, reportOutliers, reportKDEs,) = _coconut.data_field_getters(7)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reportNumber', 'reportName', 'reportKeys', 'reportMeasured', 'reportAnalysis', 'reportOutliers', 'reportKDEs'))  #131 (line in Coconut source)

class _coconut_union_DataRecord(_coconut.union_base):  #148 (line in Coconut source)
    """
    data DataRecord = Measurement Int String (Vector Measured) | Analysed Report
    """  #151 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    if TYPE_CHECKING:  #148 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Measurement], _coconut.typing.Type[Analysed]], ...]]'  #148 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataRecord]]'  #148 (line in Coconut source)
    else:  #148 (line in Coconut source)
        _coconut_union_variants = ('Measurement', 'Analysed')  #148 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DataRecord = _coconut.class_named(_coconut_py_str('DataRecord'))(_coconut_union_DataRecord)  #148 (line in Coconut source)
class Measurement(_coconut_union_DataRecord, _coconut.NamedTuple("Measurement", [("number", 'int'), ("name", 'str'), ("measured", 'T.List[Measured]')]), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('number', 'name', 'measured')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        number: int  #152 (line in Coconut source)
        name: str  #152 (line in Coconut source)
        measured: T.List[Measured]  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, name, measured,) = _coconut.data_field_getters(3)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'name', 'measured'))  #152 (line in Coconut source)
class Analysed(_coconut_union_DataRecord, _coconut.NamedTuple("Analysed", [("report", 'Report')]), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('report',)  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        report: Report  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report,) = _coconut.data_field_getters(1)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report',))  #153 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    DataRecord = Measurement | Analysed  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    _coconut_union_DataRecord.__union_variants__ = (Measurement, Analysed)  #148 (line in Coconut source)
    _coconut_union_DataRecord.__union__ = _coconut_union_DataRecord  #148 (line in Coconut source)
    DataRecord = _coconut_union_DataRecord  #148 (line in Coconut source)

__all__ = [  #156 (line in Coconut source)
    "Bench",  #157 (line in Coconut source)
    "BenchGroup",  #158 (line in Coconut source)
    "Benchmark",  #159 (line in Coconut source)
    "Benchmarkable",  #160 (line in Coconut source)
    "Environment",  #161 (line in Coconut source)
    "Measured",  #162 (line in Coconut source)
    "addPrefix",  #163 (line in Coconut source)
    "bench",  #164 (line in Coconut source)
    "benchNames",  #165 (line in Coconut source)
    "bgroup",  #166 (line in Coconut source)
    "env",  #167 (line in Coconut source)
    "envWithCleanup",  #168 (line in Coconut source)
    "measure",  #169 (line in Coconut source)
    "measureAccessors",  #170 (line in Coconut source)
    "measureKeys",  #171 (line in Coconut source)
    "nf",  #172 (line in Coconut source)
    "nfAppIO",  #173 (line in Coconut source)
    "nfIO",  #174 (line in Coconut source)
    "perBatchEnv",  #175 (line in Coconut source)
    "perBatchEnvWithCleanup",  #176 (line in Coconut source)
    "perRunEnv",  #177 (line in Coconut source)
    "perRunEnvWithCleanup",  #178 (line in Coconut source)
    "rescale",  #179 (line in Coconut source)
    "toBenchmarkable",  #180 (line in Coconut source)
    "whnf",  #181 (line in Coconut source)
    "whnfAppIO",  #182 (line in Coconut source)
    "whnfIO",  #183 (line in Coconut source)
    "Verbosity",  #184 (line in Coconut source)
    "Config",  #185 (line in Coconut source)
    "Outliers",  #186 (line in Coconut source)
    "OutlierEffect",  #187 (line in Coconut source)
    "OutlierVariance",  #188 (line in Coconut source)
    "Regression",  #189 (line in Coconut source)
    "SampleAnalysis",  #190 (line in Coconut source)
    "KDE",  #191 (line in Coconut source)
    "Report",  #192 (line in Coconut source)
    "DataRecord",  #193 (line in Coconut source)
    "Estimated",  #194 (line in Coconut source)
    "Quiet",  #195 (line in Coconut source)
    "Normal",  #196 (line in Coconut source)
    "Verbose",  #197 (line in Coconut source)
    "Unaffected",  #198 (line in Coconut source)
    "Slight",  #199 (line in Coconut source)
    "Moderate",  #200 (line in Coconut source)
    "Severe",  #201 (line in Coconut source)
    "Measurement",  #202 (line in Coconut source)
    "Analysed"]  #203 (line in Coconut source)
