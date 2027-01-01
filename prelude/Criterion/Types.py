#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2cf99961

# Compiled with Coconut version 3.4.0-post_dev138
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
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Criterion.Measurement.Types import Bench  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import BenchGroup  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Benchmark  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Benchmarkable  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Environment  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Measured  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import addPrefix  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import bench  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import benchNames  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import bgroup  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import env  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import envWithCleanup  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import measure  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import measureAccessors  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import measureKeys  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import nf  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import nfAppIO  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import nfIO  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import perBatchEnv  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import perBatchEnvWithCleanup  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import perRunEnv  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import perRunEnvWithCleanup  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import rescale  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import toBenchmarkable  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import whnf  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import whnfAppIO  #7 (line in Coconut source)
from prelude.Criterion.Measurement.Types import whnfIO  #7 (line in Coconut source)
from prelude.base.deriving import Bounded  #30 (line in Coconut source)
from prelude.base.deriving import deriving  #30 (line in Coconut source)
from prelude.base.deriving import Enum  #30 (line in Coconut source)
from prelude.base.deriving import Ord  #30 (line in Coconut source)
from prelude.base.deriving import Read  #30 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.Statistics.Types import CL  #32 (line in Coconut source)
from prelude.Statistics.Types import ConfInt  #32 (line in Coconut source)
from prelude.Statistics.Types import Estimate  #32 (line in Coconut source)
from prelude.Statistics.Types import cl95  #32 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    Estimated = _coconut.TypeAliasType("Estimated", 'Estimate[ConfInt[float], float]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    Estimated = _coconut_type_alias('Estimated', 'Estimate[ConfInt[float], float]', _coconut.globals())  #35 (line in Coconut source)



@deriving(Ord, Bounded, Enum, Read)  #38 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Verbosity'))  #39 (line in Coconut source)
class _coconut_union_Verbosity(_coconut.union_base):  #39 (line in Coconut source)
    """
    data Verbosity = Quiet | Normal | Verbose
    """  #42 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Quiet], _coconut.typing.Type[Normal], _coconut.typing.Type[Verbose]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Verbosity]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('Quiet', 'Normal', 'Verbose')  #39 (line in Coconut source)
class Quiet(_coconut_union_Verbosity, _coconut.collections.namedtuple("Quiet", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class Normal(_coconut_union_Verbosity, _coconut.collections.namedtuple("Normal", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class Verbose(_coconut_union_Verbosity, _coconut.collections.namedtuple("Verbose", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)



if TYPE_CHECKING:  #39 (line in Coconut source)
    Verbosity: _coconut.typing.TypeAlias = Quiet | Normal | Verbose  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_Verbosity.__union_variants__ = (Quiet, Normal, Verbose)  #39 (line in Coconut source)
    _coconut_union_Verbosity.__union__ = _coconut_union_Verbosity  #39 (line in Coconut source)
    Verbosity = _coconut_union_Verbosity  #39 (line in Coconut source)

class Config(_coconut.NamedTuple("Config", [("confInterval", 'CL[float]'), ("timeLimit", 'float'), ("resamples", 'int'), ("regressions", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])]'), ("rawDataFile", 'Maybe[str]'), ("reportFile", 'Maybe[str]'), ("csvFile", 'Maybe[str]'), ("jsonFile", 'Maybe[str]'), ("junitFile", 'Maybe[str]'), ("verbosity", 'Verbosity'), ("template", 'str')])):  #48 (line in Coconut source)
    """
    data Config = Config
      { confInterval :: CL Double, timeLimit :: Double, resamples :: Int
      , regressions :: [([String], String)]
      , rawDataFile, reportFile, csvFile, jsonFile, junitFile :: Maybe FilePath
      , verbosity :: Verbosity, template :: FilePath }
    -- timeLimit is for how long to run each benchmark, in seconds, and
    --  resamples is how many samples the bootstrap makes. A regression is what
    --  to find the coefficients of, and what of: (["iters"], "allocated")
    """  #70 (line in Coconut source)


    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('confInterval', 'timeLimit', 'resamples', 'regressions', 'rawDataFile', 'reportFile', 'csvFile', 'jsonFile', 'junitFile', 'verbosity', 'template')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        confInterval: CL[float]  #48 (line in Coconut source)
        timeLimit: float  #48 (line in Coconut source)
        resamples: int  #48 (line in Coconut source)
        regressions: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])]  #48 (line in Coconut source)
        rawDataFile: Maybe[str]  #48 (line in Coconut source)
        reportFile: Maybe[str]  #48 (line in Coconut source)
        csvFile: Maybe[str]  #48 (line in Coconut source)
        jsonFile: Maybe[str]  #48 (line in Coconut source)
        junitFile: Maybe[str]  #48 (line in Coconut source)
        verbosity: Verbosity  #48 (line in Coconut source)
        template: str  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confInterval, timeLimit, resamples, regressions, rawDataFile, reportFile, csvFile, jsonFile, junitFile, verbosity, template,) = _coconut.data_field_getters(11)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    def __new__(cls,  #48 (line in Coconut source)
        confInterval: CL[float]=cl95,  #49 (line in Coconut source)
        timeLimit: float=5,  #50 (line in Coconut source)
        resamples: int=1000,  #51 (line in Coconut source)
        regressions: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])]=(),  #52 (line in Coconut source)
        rawDataFile: Maybe[str]=nothing,  #53 (line in Coconut source)
        reportFile: Maybe[str]=nothing,  #54 (line in Coconut source)
        csvFile: Maybe[str]=nothing,  #55 (line in Coconut source)
        jsonFile: Maybe[str]=nothing,  #56 (line in Coconut source)
        junitFile: Maybe[str]=nothing,  #57 (line in Coconut source)
        verbosity: Verbosity=Normal(),  #58 (line in Coconut source)
        template: str="default"):  #59 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (confInterval, timeLimit, resamples, regressions, rawDataFile, reportFile, csvFile, jsonFile, junitFile, verbosity, template))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #48 (line in Coconut source)
        _field_defaults = {"confInterval": __new__.__defaults__[0], "timeLimit": __new__.__defaults__[1], "resamples": __new__.__defaults__[2], "regressions": __new__.__defaults__[3], "rawDataFile": __new__.__defaults__[4], "reportFile": __new__.__defaults__[5], "csvFile": __new__.__defaults__[6], "jsonFile": __new__.__defaults__[7], "junitFile": __new__.__defaults__[8], "verbosity": __new__.__defaults__[9], "template": __new__.__defaults__[10]}  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confInterval', 'timeLimit', 'resamples', 'regressions', 'rawDataFile', 'reportFile', 'csvFile', 'jsonFile', 'junitFile', 'verbosity', 'template'))  #48 (line in Coconut source)

@deriving(Read)  #73 (line in Coconut source)
class Outliers(_coconut.NamedTuple("Outliers", [("samplesSeen", 'int'), ("lowSevere", 'int'), ("lowMild", 'int'), ("highMild", 'int'), ("highSevere", 'int')])):  #74 (line in Coconut source)
    """
    data Outliers = Outliers {samplesSeen, lowSevere, lowMild, highMild, highSevere :: Int64}
    -- how many samples are further from the middle half of them than 1.5
    --  times its size (mild), or 3 times (severe)
    """  #85 (line in Coconut source)

    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('samplesSeen', 'lowSevere', 'lowMild', 'highMild', 'highSevere')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        samplesSeen: int  #74 (line in Coconut source)
        lowSevere: int  #74 (line in Coconut source)
        lowMild: int  #74 (line in Coconut source)
        highMild: int  #74 (line in Coconut source)
        highSevere: int  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (samplesSeen, lowSevere, lowMild, highMild, highSevere,) = _coconut.data_field_getters(5)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    def __new__(cls,  #74 (line in Coconut source)
        samplesSeen: int=0,  #75 (line in Coconut source)
        lowSevere: int=0,  #76 (line in Coconut source)
        lowMild: int=0,  #77 (line in Coconut source)
        highMild: int=0,  #78 (line in Coconut source)
        highSevere: int=0):  #79 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (samplesSeen, lowSevere, lowMild, highMild, highSevere))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #74 (line in Coconut source)
        _field_defaults = {"samplesSeen": __new__.__defaults__[0], "lowSevere": __new__.__defaults__[1], "lowMild": __new__.__defaults__[2], "highMild": __new__.__defaults__[3], "highSevere": __new__.__defaults__[4]}  #74 (line in Coconut source)

    @_coconut_tco  #87 (line in Coconut source)
    def __mappend__(self, other: Outliers) -> Outliers:  #87 (line in Coconut source)
        return _coconut_tail_call_of(Outliers)(  #87 (line in Coconut source)
            *[x + y for x, y in zip(self, other)])  #88 (line in Coconut source)


    @staticmethod  #91 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def __mempty__() -> Outliers:  #92 (line in Coconut source)
        return _coconut_tail_call_of(Outliers)()  #92 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('samplesSeen', 'lowSevere', 'lowMild', 'highMild', 'highSevere'))  #92 (line in Coconut source)

@deriving(Ord, Read)  #95 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('OutlierEffect'))  #96 (line in Coconut source)
class _coconut_union_OutlierEffect(_coconut.union_base):  #96 (line in Coconut source)
    """
    data OutlierEffect = Unaffected | Slight | Moderate | Severe
    -- how much of the variance is because of outliers: less than 1%, 10%,
    --  50%, or more, for which the measurements are useless
    """  #101 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    if TYPE_CHECKING:  #96 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unaffected], _coconut.typing.Type[Slight], _coconut.typing.Type[Moderate], _coconut.typing.Type[Severe]], ...]]'  #96 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OutlierEffect]]'  #96 (line in Coconut source)
    else:  #96 (line in Coconut source)
        _coconut_union_variants = ('Unaffected', 'Slight', 'Moderate', 'Severe')  #96 (line in Coconut source)
class Unaffected(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Unaffected", ()), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ()  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)

class Slight(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Slight", ()), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ()  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)

class Moderate(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Moderate", ()), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ()  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)

class Severe(_coconut_union_OutlierEffect, _coconut.collections.namedtuple("Severe", ()), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ()  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)



if TYPE_CHECKING:  #96 (line in Coconut source)
    OutlierEffect: _coconut.typing.TypeAlias = Unaffected | Slight | Moderate | Severe  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    _coconut_union_OutlierEffect.__union_variants__ = (Unaffected, Slight, Moderate, Severe)  #96 (line in Coconut source)
    _coconut_union_OutlierEffect.__union__ = _coconut_union_OutlierEffect  #96 (line in Coconut source)
    OutlierEffect = _coconut_union_OutlierEffect  #96 (line in Coconut source)

@deriving(Read)  #108 (line in Coconut source)
class OutlierVariance(_coconut.NamedTuple("OutlierVariance", [("ovEffect", 'OutlierEffect'), ("ovDesc", 'str'), ("ovFraction", 'float')])):  #109 (line in Coconut source)
    """
    data OutlierVariance = OutlierVariance {ovEffect :: OutlierEffect, ovDesc :: String, ovFraction :: Double}
    """  #112 (line in Coconut source)


    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('ovEffect', 'ovDesc', 'ovFraction')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        ovEffect: OutlierEffect  #109 (line in Coconut source)
        ovDesc: str  #109 (line in Coconut source)
        ovFraction: float  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ovEffect, ovDesc, ovFraction,) = _coconut.data_field_getters(3)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ovEffect', 'ovDesc', 'ovFraction'))  #109 (line in Coconut source)

class Regression(_coconut.NamedTuple("Regression", [("regResponder", 'str'), ("regCoeffs", 'T.Mapping[str, Estimated]'), ("regRSquare", 'Estimated')])):  #115 (line in Coconut source)
    """
    data Regression = Regression
      { regResponder :: String, regCoeffs :: Map String (Estimate ConfInt Double)
      , regRSquare :: Estimate ConfInt Double }
    -- regCoeffs also has "y", for the constant term
    """  #125 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('regResponder', 'regCoeffs', 'regRSquare')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        regResponder: str  #115 (line in Coconut source)
        regCoeffs: T.Mapping[str, Estimated]  #115 (line in Coconut source)
        regRSquare: Estimated  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (regResponder, regCoeffs, regRSquare,) = _coconut.data_field_getters(3)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('regResponder', 'regCoeffs', 'regRSquare'))  #115 (line in Coconut source)

class SampleAnalysis(_coconut.NamedTuple("SampleAnalysis", [("anRegress", 'T.List[Regression]'), ("anMean", 'Estimated'), ("anStdDev", 'Estimated'), ("anOutlierVar", 'OutlierVariance')])):  #128 (line in Coconut source)
    """
    data SampleAnalysis = SampleAnalysis
      { anRegress :: [Regression], anMean, anStdDev :: Estimate ConfInt Double
      , anOutlierVar :: OutlierVariance }
    """  #138 (line in Coconut source)


    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('anRegress', 'anMean', 'anStdDev', 'anOutlierVar')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        anRegress: T.List[Regression]  #128 (line in Coconut source)
        anMean: Estimated  #128 (line in Coconut source)
        anStdDev: Estimated  #128 (line in Coconut source)
        anOutlierVar: OutlierVariance  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anRegress, anMean, anStdDev, anOutlierVar,) = _coconut.data_field_getters(4)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anRegress', 'anMean', 'anStdDev', 'anOutlierVar'))  #128 (line in Coconut source)

@deriving(Read)  #141 (line in Coconut source)
class KDE(_coconut.NamedTuple("KDE", [("kdeType", 'str'), ("kdeValues", 'T.List[float]'), ("kdePDF", 'T.List[float]')])):  #142 (line in Coconut source)
    """
    data KDE = KDE {kdeType :: String, kdeValues, kdePDF :: Vector Double}
    -- points of an estimate of the distribution
    """  #146 (line in Coconut source)


    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('kdeType', 'kdeValues', 'kdePDF')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        kdeType: str  #142 (line in Coconut source)
        kdeValues: T.List[float]  #142 (line in Coconut source)
        kdePDF: T.List[float]  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kdeType, kdeValues, kdePDF,) = _coconut.data_field_getters(3)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kdeType', 'kdeValues', 'kdePDF'))  #142 (line in Coconut source)

class Report(_coconut.NamedTuple("Report", [("reportNumber", 'int'), ("reportName", 'str'), ("reportKeys", 'T.List[str]'), ("reportMeasured", 'T.List[Measured]'), ("reportAnalysis", 'SampleAnalysis'), ("reportOutliers", 'Outliers'), ("reportKDEs", 'T.List[KDE]')])):  #149 (line in Coconut source)
    """
    data Report = Report
      { reportNumber :: Int, reportName :: String, reportKeys :: [String]
      , reportMeasured :: Vector Measured, reportAnalysis :: SampleAnalysis
      , reportOutliers :: Outliers, reportKDEs :: [KDE] }
    """  #163 (line in Coconut source)


    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('reportNumber', 'reportName', 'reportKeys', 'reportMeasured', 'reportAnalysis', 'reportOutliers', 'reportKDEs')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        reportNumber: int  #149 (line in Coconut source)
        reportName: str  #149 (line in Coconut source)
        reportKeys: T.List[str]  #149 (line in Coconut source)
        reportMeasured: T.List[Measured]  #149 (line in Coconut source)
        reportAnalysis: SampleAnalysis  #149 (line in Coconut source)
        reportOutliers: Outliers  #149 (line in Coconut source)
        reportKDEs: T.List[KDE]  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reportNumber, reportName, reportKeys, reportMeasured, reportAnalysis, reportOutliers, reportKDEs,) = _coconut.data_field_getters(7)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reportNumber', 'reportName', 'reportKeys', 'reportMeasured', 'reportAnalysis', 'reportOutliers', 'reportKDEs'))  #149 (line in Coconut source)

class _coconut_union_DataRecord(_coconut.union_base):  #166 (line in Coconut source)
    """
    data DataRecord = Measurement Int String (Vector Measured) | Analysed Report
    """  #169 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    if TYPE_CHECKING:  #166 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Measurement], _coconut.typing.Type[Analysed]], ...]]'  #166 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataRecord]]'  #166 (line in Coconut source)
    else:  #166 (line in Coconut source)
        _coconut_union_variants = ('Measurement', 'Analysed')  #166 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DataRecord = _coconut.class_named(_coconut_py_str('DataRecord'))(_coconut_union_DataRecord)  #166 (line in Coconut source)
class Measurement(_coconut_union_DataRecord, _coconut.NamedTuple("Measurement", [("number", 'int'), ("name", 'str'), ("measured", 'T.List[Measured]')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('number', 'name', 'measured')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        number: int  #170 (line in Coconut source)
        name: str  #170 (line in Coconut source)
        measured: T.List[Measured]  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, name, measured,) = _coconut.data_field_getters(3)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'name', 'measured'))  #170 (line in Coconut source)
class Analysed(_coconut_union_DataRecord, _coconut.NamedTuple("Analysed", [("report", 'Report')]), _coconut.union_variant):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('report',)  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        report: Report  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report,) = _coconut.data_field_getters(1)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report',))  #171 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    DataRecord: _coconut.typing.TypeAlias = Measurement | Analysed  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    _coconut_union_DataRecord.__union_variants__ = (Measurement, Analysed)  #166 (line in Coconut source)
    _coconut_union_DataRecord.__union__ = _coconut_union_DataRecord  #166 (line in Coconut source)
    DataRecord = _coconut_union_DataRecord  #166 (line in Coconut source)

__all__ = [  #174 (line in Coconut source)
    "Bench",  #175 (line in Coconut source)
    "BenchGroup",  #176 (line in Coconut source)
    "Benchmark",  #177 (line in Coconut source)
    "Benchmarkable",  #178 (line in Coconut source)
    "Environment",  #179 (line in Coconut source)
    "Measured",  #180 (line in Coconut source)
    "addPrefix",  #181 (line in Coconut source)
    "bench",  #182 (line in Coconut source)
    "benchNames",  #183 (line in Coconut source)
    "bgroup",  #184 (line in Coconut source)
    "env",  #185 (line in Coconut source)
    "envWithCleanup",  #186 (line in Coconut source)
    "measure",  #187 (line in Coconut source)
    "measureAccessors",  #188 (line in Coconut source)
    "measureKeys",  #189 (line in Coconut source)
    "nf",  #190 (line in Coconut source)
    "nfAppIO",  #191 (line in Coconut source)
    "nfIO",  #192 (line in Coconut source)
    "perBatchEnv",  #193 (line in Coconut source)
    "perBatchEnvWithCleanup",  #194 (line in Coconut source)
    "perRunEnv",  #195 (line in Coconut source)
    "perRunEnvWithCleanup",  #196 (line in Coconut source)
    "rescale",  #197 (line in Coconut source)
    "toBenchmarkable",  #198 (line in Coconut source)
    "whnf",  #199 (line in Coconut source)
    "whnfAppIO",  #200 (line in Coconut source)
    "whnfIO",  #201 (line in Coconut source)
    "Verbosity",  #202 (line in Coconut source)
    "Config",  #203 (line in Coconut source)
    "Outliers",  #204 (line in Coconut source)
    "OutlierEffect",  #205 (line in Coconut source)
    "OutlierVariance",  #206 (line in Coconut source)
    "Regression",  #207 (line in Coconut source)
    "SampleAnalysis",  #208 (line in Coconut source)
    "KDE",  #209 (line in Coconut source)
    "Report",  #210 (line in Coconut source)
    "DataRecord",  #211 (line in Coconut source)
    "Estimated",  #212 (line in Coconut source)
    "Quiet",  #213 (line in Coconut source)
    "Normal",  #214 (line in Coconut source)
    "Verbose",  #215 (line in Coconut source)
    "Unaffected",  #216 (line in Coconut source)
    "Slight",  #217 (line in Coconut source)
    "Moderate",  #218 (line in Coconut source)
    "Severe",  #219 (line in Coconut source)
    "Measurement",  #220 (line in Coconut source)
    "Analysed"]  #221 (line in Coconut source)
