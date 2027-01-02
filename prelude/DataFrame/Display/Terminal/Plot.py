#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe3459680

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/DataFrame/Display/Terminal/Plot.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Display.Terminal.Plot: charts of data frames' columns, on Granite.

Each kind has a record of what to draw (mkBar("team") is the simplest), an action
that prints it, and a function with Chart after its name that gives the text.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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


import math as _math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
import prelude.Granite as _Granite  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import putStrLn  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #13 (line in Coconut source)
from prelude.DataFrame.Internal import Statistics as _Statistics  #14 (line in Coconut source)
from prelude.DataFrame.Internal.Column import isNumeric  #15 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import DataFrame  #16 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import unsafeGetColumn  #16 (line in Coconut source)
from prelude.Granite import Plot  #17 (line in Coconut source)
from prelude.Granite import defPlot  #17 (line in Coconut source)


class _coconut_union_Agg(_coconut.union_base):  #20 (line in Coconut source)
    """
    data Agg = Count | Sum | Mean | Median | Min | Max
    -- what a group's bar or slice shows. Count is of rows, and needs no column
    """  #24 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Count], _coconut.typing.Type[Sum], _coconut.typing.Type[Mean], _coconut.typing.Type[Median], _coconut.typing.Type[Min], _coconut.typing.Type[Max]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Agg]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('Count', 'Sum', 'Mean', 'Median', 'Min', 'Max')  #20 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Agg = _coconut.class_named(_coconut_py_str('Agg'))(_coconut_union_Agg)  #20 (line in Coconut source)
class Count(_coconut_union_Agg, _coconut.collections.namedtuple("Count", ()), _coconut.union_variant):  #25 (line in Coconut source)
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

class Sum(_coconut_union_Agg, _coconut.collections.namedtuple("Sum", ()), _coconut.union_variant):  #26 (line in Coconut source)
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

class Mean(_coconut_union_Agg, _coconut.collections.namedtuple("Mean", ()), _coconut.union_variant):  #27 (line in Coconut source)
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

class Median(_coconut_union_Agg, _coconut.collections.namedtuple("Median", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class Min(_coconut_union_Agg, _coconut.collections.namedtuple("Min", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class Max(_coconut_union_Agg, _coconut.collections.namedtuple("Max", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)



if TYPE_CHECKING:  #20 (line in Coconut source)
    Agg: _coconut.typing.TypeAlias = Count | Sum | Mean | Median | Min | Max  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_Agg.__union_variants__ = (Count, Sum, Mean, Median, Min, Max)  #20 (line in Coconut source)
    _coconut_union_Agg.__union__ = _coconut_union_Agg  #20 (line in Coconut source)
    Agg = _coconut_union_Agg  #20 (line in Coconut source)

@_coconut_tco  #33 (line in Coconut source)
def aggLabel(agg: Agg) -> str:  #33 (line in Coconut source)
    """
    aggLabel :: Agg -> Text
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(type(agg).__name__.lower)()  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aggLabel)  #33 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def _reduced(agg: Agg, xs: _coconut.typing.Sequence[float]) -> float:  #40 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #40 (line in Coconut source)
            if _coconut.isinstance(agg, Count) or _coconut.isinstance(agg, Sum) or _coconut.isinstance(agg, Mean) or _coconut.isinstance(agg, Median) or _coconut.isinstance(agg, Min) or _coconut.isinstance(agg, Max):  #40 (line in Coconut source)
                pass  #40 (line in Coconut source)
            else:  #40 (line in Coconut source)
                _coconut.match_must_be_total(agg)  #40 (line in Coconut source)
        if _coconut.isinstance(agg, Count):  #42 (line in Coconut source)
            return float(len(xs))  #42 (line in Coconut source)
        if _coconut.isinstance(agg, Sum):  #43 (line in Coconut source)
            return sum(xs)  #43 (line in Coconut source)
        if _coconut.isinstance(agg, Mean):  #44 (line in Coconut source)
            return _Statistics.mean(xs) if xs else 0.0  #44 (line in Coconut source)
        if _coconut.isinstance(agg, Median):  #45 (line in Coconut source)
            return _Statistics.median(xs) if xs else 0.0  #45 (line in Coconut source)
        if _coconut.isinstance(agg, Min):  #46 (line in Coconut source)
            return min(xs)  #46 (line in Coconut source)
        if _coconut.isinstance(agg, Max):  #47 (line in Coconut source)
            return max(xs)  #47 (line in Coconut source)


        raise _coconut.NotImplementedError  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    @_coconut_match_params('1 agg, xs', {"agg": 'Agg', "xs": '_coconut.typing.Sequence[float]', "return": 'float'})  #40 (line in Coconut source)
    def _reduced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #42 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Count):  #42 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Count and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Count, 'Count', 0)  #42 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #42 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #42 (line in Coconut source)

                return float(len(xs))  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #43 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Sum):  #43 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Sum and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Sum, 'Sum', 0)  #43 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #43 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #43 (line in Coconut source)

                return sum(xs)  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #44 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Mean):  #44 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Mean and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Mean, 'Mean', 0)  #44 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #44 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #44 (line in Coconut source)

                if xs:  #44 (line in Coconut source)
                    return _coconut_tail_call_of(_Statistics.mean)(xs)  #44 (line in Coconut source)
                return 0.0  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #45 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Median):  #45 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Median and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Median, 'Median', 0)  #45 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_10  #45 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #45 (line in Coconut source)

                if xs:  #45 (line in Coconut source)
                    return _coconut_tail_call_of(_Statistics.median)(xs)  #45 (line in Coconut source)
                return 0.0  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #46 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Min):  #46 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Min and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Min, 'Min', 0)  #46 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_13  #46 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #46 (line in Coconut source)

                return min(xs)  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #47 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Max):  #47 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Max and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, Max, 'Max', 0)  #47 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_16  #47 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #47 (line in Coconut source)

                return max(xs)  #47 (line in Coconut source)



        if _coconut_match_check_0 is False:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reduced', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)




class Bar(_coconut.NamedTuple("Bar", [("x", 'str'), ("y", 'Maybe[str]'), ("agg", 'Agg'), ("topN", 'Maybe[int]'), ("title", 'Maybe[str]'), ("plot", 'Plot')])):  #50 (line in Coconut source)
    """
    data Bar
    -- a bar for each value of x
    """  #61 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('x', 'y', 'agg', 'topN', 'title', 'plot')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        x: str  #50 (line in Coconut source)
        y: Maybe[str]  #50 (line in Coconut source)
        agg: Agg  #50 (line in Coconut source)
        topN: Maybe[int]  #50 (line in Coconut source)
        title: Maybe[str]  #50 (line in Coconut source)
        plot: Plot  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, agg, topN, title, plot,) = _coconut.data_field_getters(6)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    def __new__(cls,  #50 (line in Coconut source)
        x: str,  #51 (line in Coconut source)
        y: Maybe[str]=nothing,  #52 (line in Coconut source)
        agg: Agg=Sum(),  #53 (line in Coconut source)
        topN: Maybe[int]=nothing,  #54 (line in Coconut source)
        title: Maybe[str]=nothing,  #55 (line in Coconut source)
        plot: Plot=defPlot):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (x, y, agg, topN, title, plot))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #50 (line in Coconut source)
        _field_defaults = {"y": __new__.__defaults__[0], "agg": __new__.__defaults__[1], "topN": __new__.__defaults__[2], "title": __new__.__defaults__[3], "plot": __new__.__defaults__[4]}  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'agg', 'topN', 'title', 'plot'))  #50 (line in Coconut source)

class Histogram(_coconut.NamedTuple("Histogram", [("x", 'str'), ("bins", 'int'), ("title", 'Maybe[str]'), ("plot", 'Plot')])):  #64 (line in Coconut source)
    """
    data Histogram
    """  #72 (line in Coconut source)


    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('x', 'bins', 'title', 'plot')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        x: str  #64 (line in Coconut source)
        bins: int  #64 (line in Coconut source)
        title: Maybe[str]  #64 (line in Coconut source)
        plot: Plot  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, bins, title, plot,) = _coconut.data_field_getters(4)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    def __new__(cls,  #64 (line in Coconut source)
        x: str,  #65 (line in Coconut source)
        bins: int=30,  #66 (line in Coconut source)
        title: Maybe[str]=nothing,  #67 (line in Coconut source)
        plot: Plot=defPlot):  #68 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (x, bins, title, plot))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #64 (line in Coconut source)
        _field_defaults = {"bins": __new__.__defaults__[0], "title": __new__.__defaults__[1], "plot": __new__.__defaults__[2]}  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'bins', 'title', 'plot'))  #64 (line in Coconut source)

class Scatter(_coconut.NamedTuple("Scatter", [("x", 'str'), ("y", 'str'), ("color", 'Maybe[str]'), ("title", 'Maybe[str]'), ("plot", 'Plot')])):  #75 (line in Coconut source)
    """
    data Scatter
    -- with a color for each value of another column, if there is one
    """  #85 (line in Coconut source)


    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('x', 'y', 'color', 'title', 'plot')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        x: str  #75 (line in Coconut source)
        y: str  #75 (line in Coconut source)
        color: Maybe[str]  #75 (line in Coconut source)
        title: Maybe[str]  #75 (line in Coconut source)
        plot: Plot  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, color, title, plot,) = _coconut.data_field_getters(5)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    def __new__(cls,  #75 (line in Coconut source)
        x: str,  #76 (line in Coconut source)
        y: str,  #77 (line in Coconut source)
        color: Maybe[str]=nothing,  #78 (line in Coconut source)
        title: Maybe[str]=nothing,  #79 (line in Coconut source)
        plot: Plot=defPlot):  #80 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (x, y, color, title, plot))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #75 (line in Coconut source)
        _field_defaults = {"color": __new__.__defaults__[0], "title": __new__.__defaults__[1], "plot": __new__.__defaults__[2]}  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'color', 'title', 'plot'))  #75 (line in Coconut source)

class Line(_coconut.NamedTuple("Line", [("x", 'str'), ("y", '_coconut.typing.Sequence[str]'), ("title", 'Maybe[str]'), ("plot", 'Plot')])):  #88 (line in Coconut source)
    """
    data Line
    """  #91 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('x', 'y', 'title', 'plot')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        x: str  #88 (line in Coconut source)
        y: _coconut.typing.Sequence[str]  #88 (line in Coconut source)
        title: Maybe[str]  #88 (line in Coconut source)
        plot: Plot  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, title, plot,) = _coconut.data_field_getters(4)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    def __new__(cls, x: str, y: _coconut.typing.Sequence[str], title: Maybe[str]=nothing, plot: Plot=defPlot):  #88 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (x, y, title, plot))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #88 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "plot": __new__.__defaults__[1]}  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'title', 'plot'))  #88 (line in Coconut source)

class Pie(_coconut.NamedTuple("Pie", [("values", 'str'), ("names", 'Maybe[str]'), ("agg", 'Agg'), ("topN", 'Maybe[int]'), ("title", 'Maybe[str]'), ("plot", 'Plot')])):  #94 (line in Coconut source)
    """
    data Pie
    """  #104 (line in Coconut source)


    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('values', 'names', 'agg', 'topN', 'title', 'plot')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        values: str  #94 (line in Coconut source)
        names: Maybe[str]  #94 (line in Coconut source)
        agg: Agg  #94 (line in Coconut source)
        topN: Maybe[int]  #94 (line in Coconut source)
        title: Maybe[str]  #94 (line in Coconut source)
        plot: Plot  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (values, names, agg, topN, title, plot,) = _coconut.data_field_getters(6)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    def __new__(cls,  #94 (line in Coconut source)
        values: str,  #95 (line in Coconut source)
        names: Maybe[str]=nothing,  #96 (line in Coconut source)
        agg: Agg=Count(),  #97 (line in Coconut source)
        topN: Maybe[int]=Just(8),  #98 (line in Coconut source)
        title: Maybe[str]=nothing,  #99 (line in Coconut source)
        plot: Plot=defPlot):  #100 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (values, names, agg, topN, title, plot))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #94 (line in Coconut source)
        _field_defaults = {"names": __new__.__defaults__[0], "agg": __new__.__defaults__[1], "topN": __new__.__defaults__[2], "title": __new__.__defaults__[3], "plot": __new__.__defaults__[4]}  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('values', 'names', 'agg', 'topN', 'title', 'plot'))  #94 (line in Coconut source)

class Box(_coconut.NamedTuple("Box", [("y", '_coconut.typing.Sequence[str]'), ("title", 'Maybe[str]'), ("plot", 'Plot')])):  #107 (line in Coconut source)
    """
    data Box
    """  #110 (line in Coconut source)


    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('y', 'title', 'plot')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        y: _coconut.typing.Sequence[str]  #107 (line in Coconut source)
        title: Maybe[str]  #107 (line in Coconut source)
        plot: Plot  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (y, title, plot,) = _coconut.data_field_getters(3)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    def __new__(cls, y: _coconut.typing.Sequence[str], title: Maybe[str]=nothing, plot: Plot=defPlot):  #107 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (y, title, plot))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #107 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "plot": __new__.__defaults__[1]}  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('y', 'title', 'plot'))  #107 (line in Coconut source)

mkBar = Bar  #113 (line in Coconut source)
mkHistogram = Histogram  #114 (line in Coconut source)
mkScatter = Scatter  #115 (line in Coconut source)
mkLine = Line  #116 (line in Coconut source)
mkPie = Pie  #117 (line in Coconut source)
mkBox = Box  #118 (line in Coconut source)


# What to draw:


@_coconut_tco  #124 (line in Coconut source)
def extractNumericColumn(name: str, df: DataFrame) -> T.List[float]:  #124 (line in Coconut source)
    """
    extractNumericColumn :: Text -> DataFrame -> [Double]
    -- a column's numbers, with NaN for what's missing
    """  #128 (line in Coconut source)
    column = unsafeGetColumn(name, df, "plot")  #129 (line in Coconut source)
    if isNumeric(column):  #137 (line in Coconut source)
        return [float(x.x) if (isinstance)(x, Just)  #132 (line in Coconut source)
                else _math.nan if (isinstance)(x, Nothing)  #133 (line in Coconut source)
                else float(x)  #134 (line in Coconut source)
                for x in column.values]  #135 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Column {name} is not numeric")  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractNumericColumn)  #124 (line in Coconut source)


def extractStringColumn(name: str, df: DataFrame) -> T.List[str]:  #141 (line in Coconut source)
    """
    extractStringColumn :: Text -> DataFrame -> [Text]
    """  #144 (line in Coconut source)
    return [_label(x) for x in unsafeGetColumn(name, df, "plot").values]  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractStringColumn)  #141 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def _label(x: T.Any) -> str:  #148 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        if _coconut.isinstance(x, str):  #150 (line in Coconut source)
            _coconut_case_x_0 = x  #150 (line in Coconut source)
            return _coconut_case_x_0  #150 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #151 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #151 (line in Coconut source)
            return _label(_coconut_case_x_1)  #151 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #152 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #152 (line in Coconut source)
            return "null"  #152 (line in Coconut source)
        return show(x)  #153 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #148 (line in Coconut source)
    def _label(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)

        while True:  #148 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #148 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
            if not _coconut_match_check_1:  #150 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_18, str):  #150 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_1 = True  #150 (line in Coconut source)
                if _coconut_match_check_1:  #150 (line in Coconut source)
                    x = _coconut_match_set_name_x  #150 (line in Coconut source)

                    return x  #150 (line in Coconut source)

            if not _coconut_match_check_1:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
                if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #151 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #151 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #151 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #151 (line in Coconut source)
                            if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                _coconut_match_check_1 = True  #151 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #151 (line in Coconut source)
                            _coconut_match_check_1 = None  #151 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, Just, 'Just', 1, ())  #151 (line in Coconut source)
                if _coconut_match_check_1:  #151 (line in Coconut source)
                    x = _coconut_match_set_name_x  #151 (line in Coconut source)

                    try:  #151 (line in Coconut source)
                        _coconut_tre_check_0 = _label is _coconut_recursive_func_0  #151 (line in Coconut source)
                    except _coconut.NameError:  #151 (line in Coconut source)
                        _coconut_tre_check_0 = False  #151 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #151 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #151 (line in Coconut source)
                        continue  #151 (line in Coconut source)
                    else:  #151 (line in Coconut source)
                        return _coconut_tail_call_of(_label)(x)  #151 (line in Coconut source)


            if not _coconut_match_check_1:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #152 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #152 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #152 (line in Coconut source)
                            if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                _coconut_match_check_1 = True  #152 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #152 (line in Coconut source)
                            _coconut_match_check_1 = None  #152 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, Nothing, 'Nothing', 0, ())  #152 (line in Coconut source)
                if _coconut_match_check_1:  #152 (line in Coconut source)

                    return "null"  #152 (line in Coconut source)

            if not _coconut_match_check_1:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_1 = True  #153 (line in Coconut source)
                if _coconut_match_check_1:  #153 (line in Coconut source)
                    x = _coconut_match_set_name_x  #153 (line in Coconut source)

                    return _coconut_tail_call_of(show)(x)  #153 (line in Coconut source)



            if not _coconut_match_check_1:  #148 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _label', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #148 (line in Coconut source)
            return None  #148 (line in Coconut source)

    _coconut_recursive_func_0 = _label  #148 (line in Coconut source)



def aggregateByGroup(  #156 (line in Coconut source)
    agg: Agg,  #157 (line in Coconut source)
    group: str,  #158 (line in Coconut source)
    value: Maybe[str],  #159 (line in Coconut source)
    df: DataFrame  #160 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[str, float])]:  #161 (line in Coconut source)
    """
    aggregateByGroup :: Agg -> Text -> Maybe Text -> DataFrame -> [(Text, Double)]
    """  #164 (line in Coconut source)
    groups = extractStringColumn(group, df)  #165 (line in Coconut source)
    values = (  #166 (line in Coconut source)
        extractNumericColumn(value.x, df)  #167 (line in Coconut source)
        if (isinstance)(value, Just) and not (_coconut.isinstance)(agg, Count)  #168 (line in Coconut source)
        else [1.0,] * df.size  #169 (line in Coconut source)
        if (_coconut.isinstance)(agg, Count)  #170 (line in Coconut source)
        else error(  #171 (line in Coconut source)
            f"Aggregation {show(agg)} requires a value column; "  #172 (line in Coconut source)
            + "only Count works without one."))  #173 (line in Coconut source)
    found = collectby(_coconut.operator.itemgetter((0)), zip(groups, values), _coconut.operator.itemgetter((1)))  #176 (line in Coconut source)
    return [  #177 (line in Coconut source)
        (key, _reduced(agg, [x for x in xs if x == x])) for key, xs in found.items()]  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aggregateByGroup)  #156 (line in Coconut source)


def groupWithOther(  #182 (line in Coconut source)
    n: int,  #183 (line in Coconut source)
    items: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])],  #184 (line in Coconut source)
    described: (_coconut.typing.Callable[[float], str])=(lambda _share: "")  #185 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[str, float])]:  #186 (line in Coconut source)
    """
    groupWithOther :: Int -> [(Text, Double)] -> [(Text, Double)]
    -- the greatest, and one for all of the others
    """  #190 (line in Coconut source)
    ordered = sorted(items, key=(lambda item: -item[1]))  #191 (line in Coconut source)
    rest = ordered[n:]  #192 (line in Coconut source)
    left = sum((x for _, x in rest))  #193 (line in Coconut source)
    total = sum((x for _, x in items))  #194 (line in Coconut source)
    return ordered[:n] + (  #195 (line in Coconut source)
        [(f"Other ({len(rest)} items{described(left / total)})", left),]  #196 (line in Coconut source)
        if rest and left else [])  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWithOther)  #182 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def groupWithOtherForPie(n: int, items: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]) -> T.List[(_coconut.typing.Tuple[str, float])]:  #201 (line in Coconut source)
    """
    groupWithOtherForPie :: Int -> [(Text, Double)] -> [(Text, Double)]
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(groupWithOther)(n, items, lambda share: f", {round(100 * share)}%")  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWithOtherForPie)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _titled(plot: Plot, title: Maybe[str], default: str) -> Plot:  #208 (line in Coconut source)
    return _coconut_tail_call_of(plot._replace)(plotTitle=fromMaybe(default, title))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_titled)  #208 (line in Coconut source)


if TYPE_CHECKING:  #212 (line in Coconut source)
    def _bar_title(agg: Agg, y: Maybe[str], x: str) -> str:  #212 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #212 (line in Coconut source)
            if _coconut.isinstance(agg, Count):  #212 (line in Coconut source)
                pass  #212 (line in Coconut source)
            else:  #212 (line in Coconut source)
                _coconut.match_unhandled(agg)  #212 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #212 (line in Coconut source)
                    pass  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #212 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        if _coconut.isinstance(agg, Count):  #214 (line in Coconut source)
            return "count by " + x  #214 (line in Coconut source)
        if _coconut.isinstance(y, Just):  #215 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #215 (line in Coconut source)
            return f"{aggLabel(agg)}({_coconut_case_y_0}) by {x}"  #215 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #216 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_1):  #216 (line in Coconut source)
            return f"{aggLabel(agg)} by {x}"  #216 (line in Coconut source)


        raise _coconut.NotImplementedError  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    @_coconut_match_params('2 agg, y, x', {"agg": 'Agg', "y": 'Maybe[str]', "x": 'str', "return": 'str'})  #212 (line in Coconut source)
    def _bar_title(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
        if not _coconut_match_check_2:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Count):  #214 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Count and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, Count, 'Count', 0)  #214 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #214 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_2 = True  #214 (line in Coconut source)
            if _coconut_match_check_2:  #214 (line in Coconut source)
                x = _coconut_match_set_name_x  #214 (line in Coconut source)

                return "count by " + x  #214 (line in Coconut source)

        if not _coconut_match_check_2:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("agg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_set_name_agg = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #215 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #215 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #215 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_29[0]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_2 = True  #215 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #215 (line in Coconut source)
                        _coconut_match_check_2 = None  #215 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, Just, 'Just', 1, ())  #215 (line in Coconut source)
            if _coconut_match_check_2:  #215 (line in Coconut source)
                agg = _coconut_match_set_name_agg  #215 (line in Coconut source)
                y = _coconut_match_set_name_y  #215 (line in Coconut source)
                x = _coconut_match_set_name_x  #215 (line in Coconut source)

                return f"{aggLabel(agg)}({y}) by {x}"  #215 (line in Coconut source)

        if not _coconut_match_check_2:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("agg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_set_name_agg = _coconut_match_args[0]  #216 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #216 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #216 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #216 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_2 = True  #216 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #216 (line in Coconut source)
                        _coconut_match_check_2 = None  #216 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, Nothing, 'Nothing', 0, ())  #216 (line in Coconut source)
            if _coconut_match_check_2:  #216 (line in Coconut source)
                agg = _coconut_match_set_name_agg  #216 (line in Coconut source)
                x = _coconut_match_set_name_x  #216 (line in Coconut source)

                return f"{aggLabel(agg)} by {x}"  #216 (line in Coconut source)



        if not _coconut_match_check_2:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bar_title', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #212 (line in Coconut source)




@_coconut_tco  #219 (line in Coconut source)
def barChart(spec: Bar, df: DataFrame) -> str:  #219 (line in Coconut source)
    """
    barChart :: Bar -> DataFrame -> Text
    """  #222 (line in Coconut source)
    agg = spec.agg if (isinstance)(spec.y, Just) else Count()  #223 (line in Coconut source)
    rows = aggregateByGroup(agg, spec.x, spec.y, df)  #224 (line in Coconut source)
    return _coconut_tail_call_of(_Granite.bars)(  #225 (line in Coconut source)
        groupWithOther(spec.topN.x, rows) if (isinstance)(spec.topN, Just) else rows,  #226 (line in Coconut source)
        _titled(spec.plot, spec.title, _bar_title(agg, spec.y, spec.x)))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(barChart)  #219 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def histogramChart(spec: Histogram, df: DataFrame) -> str:  #231 (line in Coconut source)
    """
    histogramChart :: Histogram -> DataFrame -> Text
    """  #234 (line in Coconut source)
    values = _present(extractNumericColumn(spec.x, df))  #235 (line in Coconut source)
    return _coconut_tail_call_of(_Granite.histogram)(  #236 (line in Coconut source)
        _Granite.bins(spec.bins, min(values, default=0.0), max(values, default=1.0)),  #237 (line in Coconut source)
        values,  #238 (line in Coconut source)
        _titled(spec.plot, spec.title, "histogram of " + spec.x))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histogramChart)  #231 (line in Coconut source)


def _present(xs: _coconut.typing.Sequence[float]) -> T.List[float]:  #243 (line in Coconut source)
    return [x for x in xs if x == x]  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_present)  #243 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def scatterChart(spec: Scatter, df: DataFrame) -> str:  #246 (line in Coconut source)
    """
    scatterChart :: Scatter -> DataFrame -> Text
    """  #249 (line in Coconut source)
    name = f"{spec.x} vs {spec.y}"  #250 (line in Coconut source)
    points = list(  #251 (line in Coconut source)
        zip(extractNumericColumn(spec.x, df), extractNumericColumn(spec.y, df)))  #252 (line in Coconut source)
    groups = (  #254 (line in Coconut source)
        extractStringColumn(spec.color.x, df) if (isinstance)(spec.color, Just)  #255 (line in Coconut source)
        else [name,] * df.size)  #256 (line in Coconut source)
    found = collectby(_coconut.operator.itemgetter((0)), zip(groups, points), _coconut.operator.itemgetter((1)))  #258 (line in Coconut source)
    return _coconut_tail_call_of(_Granite.scatter)(  #259 (line in Coconut source)
        [(key, _both(ps)) for key, ps in found.items()],  #260 (line in Coconut source)
        _titled(spec.plot, spec.title, name))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scatterChart)  #246 (line in Coconut source)


def _both(points: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, float])]) -> T.List[(_coconut.typing.Tuple[float, float])]:  #265 (line in Coconut source)
    """Points that have both of their coordinates."""  #266 (line in Coconut source)
    return [(x, y) for x, y in points if x == x and y == y]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #265 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def lineChart(spec: Line, df: DataFrame) -> str:  #270 (line in Coconut source)
    """
    lineChart :: Line -> DataFrame -> Text
    """  #273 (line in Coconut source)
    xs = extractNumericColumn(spec.x, df)  #274 (line in Coconut source)
    return _coconut_tail_call_of(_Granite.lineGraph)(  #275 (line in Coconut source)
        [(name, _both(zip(xs, extractNumericColumn(name, df)))) for name in spec.y],  #276 (line in Coconut source)
        _titled(spec.plot, spec.title, f"{', '.join(spec.y)} over {spec.x}"))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineChart)  #270 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def pieChart(spec: Pie, df: DataFrame) -> str:  #281 (line in Coconut source)
    """
    pieChart :: Pie -> DataFrame -> Text
    """  #284 (line in Coconut source)
    rows = _slices(spec.agg, spec.names, spec.values, df)  #285 (line in Coconut source)
    title = (  #286 (line in Coconut source)
        f"{aggLabel(spec.agg)}({spec.values}) by {spec.names.x}"  #287 (line in Coconut source)
        if (isinstance)(spec.names, Just)  #288 (line in Coconut source)
        else f"{aggLabel(spec.agg)} of {spec.values}")  #289 (line in Coconut source)
    return _coconut_tail_call_of(_Granite.pie)(  #291 (line in Coconut source)
        groupWithOtherForPie(spec.topN.x, rows) if (isinstance)(spec.topN, Just) else rows,  #292 (line in Coconut source)
        _titled(spec.plot, spec.title, title))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pieChart)  #281 (line in Coconut source)


if TYPE_CHECKING:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    def _slices(agg: Agg, names: Maybe[str], values: str, df: DataFrame) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]:  #297 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #297 (line in Coconut source)
            if _coconut.isinstance(agg, Count):  #297 (line in Coconut source)
                pass  #297 (line in Coconut source)
            else:  #297 (line in Coconut source)
                _coconut.match_unhandled(agg)  #297 (line in Coconut source)
                if _coconut.isinstance(names, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(names, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #297 (line in Coconut source)
                    pass  #297 (line in Coconut source)
                else:  #297 (line in Coconut source)
                    _coconut.match_must_be_total(names)  #297 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        if _coconut.isinstance(agg, Count):  #299 (line in Coconut source)
            return aggregateByGroup(Count(), fromMaybe(values, names), nothing, df)  #300 (line in Coconut source)
        if _coconut.isinstance(names, Just):  #301 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Just)(names))[0]  #301 (line in Coconut source)
            return aggregateByGroup(agg, name, Just(values), df)  #301 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #302 (line in Coconut source)
        if _coconut.is_instance(names, _coconut_case_instance_2):  #303 (line in Coconut source)
            return [(f"Item {i}", x) for i, x in enumerate(extractNumericColumn(values, df), 1)]  #303 (line in Coconut source)


        raise _coconut.NotImplementedError  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    @_coconut_match_params('0 agg, names, values, df', {"agg": 'Agg', "names": 'Maybe[str]', "values": 'str', "df": 'DataFrame', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]'})  #297 (line in Coconut source)
    def _slices(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #297 (line in Coconut source)
        if not _coconut_match_check_3:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("values" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("df" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #299 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #299 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("values")  #299 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("df")  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Count):  #299 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Count and _coconut.len(_coconut_match_temp_33) == 0 else _coconut_match_data_fields(_coconut_match_temp_33, Count, 'Count', 0)  #299 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_34  #299 (line in Coconut source)
                    _coconut_match_set_name_values = _coconut_match_temp_35  #299 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_36  #299 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_3 = True  #299 (line in Coconut source)
            if _coconut_match_check_3:  #299 (line in Coconut source)
                names = _coconut_match_set_name_names  #299 (line in Coconut source)
                values = _coconut_match_set_name_values  #299 (line in Coconut source)
                df = _coconut_match_set_name_df  #299 (line in Coconut source)

                return _coconut_tail_call_of(aggregateByGroup)(Count(), fromMaybe(values, names), nothing, df)  #300 (line in Coconut source)

        if not _coconut_match_check_3:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("agg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("values" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("df" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_set_name_agg = _coconut_match_args[0]  #301 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #301 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("values")  #301 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("df")  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #301 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_38, Just, 'Just', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                    _coconut_match_set_name_values = _coconut_match_temp_39  #301 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_40  #301 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #301 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_41[0]  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_3 = True  #301 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #301 (line in Coconut source)
                        _coconut_match_check_3 = None  #301 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_38, Just, 'Just', 1, ())  #301 (line in Coconut source)
            if _coconut_match_check_3:  #301 (line in Coconut source)
                agg = _coconut_match_set_name_agg  #301 (line in Coconut source)
                name = _coconut_match_set_name_name  #301 (line in Coconut source)
                values = _coconut_match_set_name_values  #301 (line in Coconut source)
                df = _coconut_match_set_name_df  #301 (line in Coconut source)

                return _coconut_tail_call_of(aggregateByGroup)(agg, name, Just(values), df)  #301 (line in Coconut source)

        if not _coconut_match_check_3:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("values" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("df" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #302 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("values")  #302 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("df")  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #302 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_42, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                    _coconut_match_set_name_values = _coconut_match_temp_43  #302 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_44  #302 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_3 = True  #302 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #302 (line in Coconut source)
                        _coconut_match_check_3 = None  #302 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_42, Nothing, 'Nothing', 0, ())  #302 (line in Coconut source)
            if _coconut_match_check_3:  #302 (line in Coconut source)
                values = _coconut_match_set_name_values  #302 (line in Coconut source)
                df = _coconut_match_set_name_df  #302 (line in Coconut source)

                return [(f"Item {i}", x) for i, x in enumerate(extractNumericColumn(values, df), 1)]  #303 (line in Coconut source)



        if not _coconut_match_check_3:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _slices', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #297 (line in Coconut source)




@_coconut_tco  #307 (line in Coconut source)
def boxChart(spec: Box, df: DataFrame) -> str:  #307 (line in Coconut source)
    """
    boxChart :: Box -> DataFrame -> Text
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_Granite.boxPlot)(  #311 (line in Coconut source)
        [(name, _present(extractNumericColumn(name, df))) for name in spec.y],  #312 (line in Coconut source)
        _titled(spec.plot, spec.title, "box plot of " + ", ".join(spec.y)))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxChart)  #307 (line in Coconut source)


def _numeric(df: DataFrame) -> T.List[str]:  #317 (line in Coconut source)
    return [name for name, c in df.columns.items() if isNumeric(c)]  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numeric)  #317 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def heatmapChart(df: DataFrame) -> str:  #321 (line in Coconut source)
    """
    heatmapChart :: DataFrame -> Text
    -- of all the numbers
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(_Granite.heatmap)([extractNumericColumn(name, df) for name in _numeric(df)], defPlot)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heatmapChart)  #321 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def correlationMatrixChart(df: DataFrame) -> str:  #329 (line in Coconut source)
    """
    correlationMatrixChart :: DataFrame -> Text
    """  #332 (line in Coconut source)
    columns = [extractNumericColumn(name, df) for name in _numeric(df)]  #333 (line in Coconut source)
    return _coconut_tail_call_of(_Granite.heatmap)([  #334 (line in Coconut source)
            [fromMaybe(_math.nan, _Statistics.correlation(xs, ys)) for ys in columns]  #336 (line in Coconut source)
            for xs in columns],  #337 (line in Coconut source)
        defPlot._replace(plotTitle="correlation matrix"))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(correlationMatrixChart)  #329 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def stackedBarsChart(category: str, values: _coconut.typing.Sequence[str], df: DataFrame) -> str:  #343 (line in Coconut source)
    """
    stackedBarsChart :: Text -> [Text] -> DataFrame -> Text
    """  #346 (line in Coconut source)
    sums = [aggregateByGroup(Sum(), category, Just(name), df) for name in values]  #347 (line in Coconut source)
    return _coconut_tail_call_of(_Granite.stackedBars)([  #348 (line in Coconut source)
            (row[0][0], [(name, x) for name, (_, x) in zip(values, row)])  #350 (line in Coconut source)
            for row in zip(*sums)],  #351 (line in Coconut source)
        defPlot)  #353 (line in Coconut source)


# Printing it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stackedBarsChart)  #343 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def bar(spec: Bar, df: DataFrame) -> IO[Unit]:  #360 (line in Coconut source)
    """
    bar :: Bar -> DataFrame -> IO ()
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(barChart(spec, df))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bar)  #360 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def histogram(spec: Histogram, df: DataFrame) -> IO[Unit]:  #367 (line in Coconut source)
    """
    histogram :: Histogram -> DataFrame -> IO ()
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(histogramChart(spec, df))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histogram)  #367 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def scatter(spec: Scatter, df: DataFrame) -> IO[Unit]:  #374 (line in Coconut source)
    """
    scatter :: Scatter -> DataFrame -> IO ()
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(scatterChart(spec, df))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scatter)  #374 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def line(spec: Line, df: DataFrame) -> IO[Unit]:  #381 (line in Coconut source)
    """
    line :: Line -> DataFrame -> IO ()
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(lineChart(spec, df))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line)  #381 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def pie(spec: Pie, df: DataFrame) -> IO[Unit]:  #388 (line in Coconut source)
    """
    pie :: Pie -> DataFrame -> IO ()
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(pieChart(spec, df))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pie)  #388 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def box(spec: Box, df: DataFrame) -> IO[Unit]:  #395 (line in Coconut source)
    """
    box :: Box -> DataFrame -> IO ()
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(boxChart(spec, df))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(box)  #395 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def heatmap(df: DataFrame) -> IO[Unit]:  #402 (line in Coconut source)
    """
    heatmap, correlationMatrix :: DataFrame -> IO ()
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(heatmapChart(df))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heatmap)  #402 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def correlationMatrix(df: DataFrame) -> IO[Unit]:  #409 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(show(list(enumerate(_numeric(df)))) + "\n" + correlationMatrixChart(df))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(correlationMatrix)  #409 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def plotBars(name: str, df: DataFrame) -> IO[Unit]:  #413 (line in Coconut source)
    """
    plotBars, plotHistogram :: Text -> DataFrame -> IO ()
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(bar)(Bar(name), df)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotBars)  #413 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def plotHistogram(name: str, df: DataFrame) -> IO[Unit]:  #420 (line in Coconut source)
    return _coconut_tail_call_of(histogram)(Histogram(name), df)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotHistogram)  #420 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def plotScatter(x: str, y: str, df: DataFrame) -> IO[Unit]:  #424 (line in Coconut source)
    """
    plotScatter :: Text -> Text -> DataFrame -> IO ()
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(scatter)(Scatter(x, y), df)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotScatter)  #424 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def plotLines(x: str, ys: _coconut.typing.Sequence[str], df: DataFrame) -> IO[Unit]:  #431 (line in Coconut source)
    """
    plotLines :: Text -> [Text] -> DataFrame -> IO ()
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(line)(Line(x, ys), df)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotLines)  #431 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def plotPie(values: str, names: Maybe[str], df: DataFrame) -> IO[Unit]:  #438 (line in Coconut source)
    """
    plotPie :: Text -> Maybe Text -> DataFrame -> IO ()
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(pie)(Pie(values, names), df)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotPie)  #438 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def plotBoxPlots(names: _coconut.typing.Sequence[str], df: DataFrame) -> IO[Unit]:  #445 (line in Coconut source)
    """
    plotBoxPlots :: [Text] -> DataFrame -> IO ()
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(box)(Box(names), df)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotBoxPlots)  #445 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def plotStackedBars(category: str, values: _coconut.typing.Sequence[str], df: DataFrame) -> IO[Unit]:  #452 (line in Coconut source)
    """
    plotStackedBars :: Text -> [Text] -> DataFrame -> IO ()
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(stackedBarsChart(category, values, df))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotStackedBars)  #452 (line in Coconut source)


plotHeatmap = heatmap  #459 (line in Coconut source)


__all__ = [  #462 (line in Coconut source)
    "Agg",  #463 (line in Coconut source)
    "aggLabel",  #464 (line in Coconut source)
    "aggregateByGroup",  #465 (line in Coconut source)
    "bar",  #466 (line in Coconut source)
    "Bar",  #467 (line in Coconut source)
    "barChart",  #468 (line in Coconut source)
    "box",  #469 (line in Coconut source)
    "Box",  #470 (line in Coconut source)
    "boxChart",  #471 (line in Coconut source)
    "correlationMatrix",  #472 (line in Coconut source)
    "correlationMatrixChart",  #473 (line in Coconut source)
    "Count",  #474 (line in Coconut source)
    "extractNumericColumn",  #475 (line in Coconut source)
    "extractStringColumn",  #476 (line in Coconut source)
    "groupWithOther",  #477 (line in Coconut source)
    "groupWithOtherForPie",  #478 (line in Coconut source)
    "heatmap",  #479 (line in Coconut source)
    "heatmapChart",  #480 (line in Coconut source)
    "histogram",  #481 (line in Coconut source)
    "Histogram",  #482 (line in Coconut source)
    "histogramChart",  #483 (line in Coconut source)
    "line",  #484 (line in Coconut source)
    "Line",  #485 (line in Coconut source)
    "lineChart",  #486 (line in Coconut source)
    "Max",  #487 (line in Coconut source)
    "Mean",  #488 (line in Coconut source)
    "Median",  #489 (line in Coconut source)
    "Min",  #490 (line in Coconut source)
    "mkBar",  #491 (line in Coconut source)
    "mkBox",  #492 (line in Coconut source)
    "mkHistogram",  #493 (line in Coconut source)
    "mkLine",  #494 (line in Coconut source)
    "mkPie",  #495 (line in Coconut source)
    "mkScatter",  #496 (line in Coconut source)
    "pie",  #497 (line in Coconut source)
    "Pie",  #498 (line in Coconut source)
    "pieChart",  #499 (line in Coconut source)
    "plotBars",  #500 (line in Coconut source)
    "plotBoxPlots",  #501 (line in Coconut source)
    "plotHeatmap",  #502 (line in Coconut source)
    "plotHistogram",  #503 (line in Coconut source)
    "plotLines",  #504 (line in Coconut source)
    "plotPie",  #505 (line in Coconut source)
    "plotScatter",  #506 (line in Coconut source)
    "plotStackedBars",  #507 (line in Coconut source)
    "scatter",  #508 (line in Coconut source)
    "Scatter",  #509 (line in Coconut source)
    "scatterChart",  #510 (line in Coconut source)
    "stackedBarsChart",  #511 (line in Coconut source)
    "Sum"]  #512 (line in Coconut source)
