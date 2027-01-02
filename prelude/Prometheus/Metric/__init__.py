#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc2fe058b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Prometheus/Metric/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Prometheus.Metric (from the prometheus-client package): what metrics are."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from prelude.base.io import IO  #3 (line in Coconut source)
from prelude.Prometheus.Info import Info  #4 (line in Coconut source)
from prelude.Prometheus.Label import LabelPairs  #5 (line in Coconut source)


class _coconut_union_SampleType(_coconut.union_base):  #8 (line in Coconut source)
    """
    data SampleType = CounterType | GaugeType | SummaryType | HistogramType | UntypedType
    """  #11 (line in Coconut source)
    __slots__ = ()  #8 (line in Coconut source)
    if TYPE_CHECKING:  #8 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CounterType], _coconut.typing.Type[GaugeType], _coconut.typing.Type[SummaryType], _coconut.typing.Type[HistogramType], _coconut.typing.Type[UntypedType]], ...]]'  #8 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SampleType]]'  #8 (line in Coconut source)
    else:  #8 (line in Coconut source)
        _coconut_union_variants = ('CounterType', 'GaugeType', 'SummaryType', 'HistogramType', 'UntypedType')  #8 (line in Coconut source)

    if TYPE_CHECKING:  #19 (line in Coconut source)
        def __show__(self: SampleType) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #19 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #19 (line in Coconut source)
                if _coconut.isinstance(self, CounterType) or _coconut.isinstance(self, GaugeType) or _coconut.isinstance(self, SummaryType) or _coconut.isinstance(self, HistogramType) or _coconut.isinstance(self, UntypedType):  #19 (line in Coconut source)
                    pass  #19 (line in Coconut source)
                else:  #19 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #19 (line in Coconut source)
            if _coconut.isinstance(self, CounterType):  #21 (line in Coconut source)
                return "counter"  #21 (line in Coconut source)
            if _coconut.isinstance(self, GaugeType):  #22 (line in Coconut source)
                return "gauge"  #22 (line in Coconut source)
            if _coconut.isinstance(self, SummaryType):  #23 (line in Coconut source)
                return "summary"  #23 (line in Coconut source)
            if _coconut.isinstance(self, HistogramType):  #24 (line in Coconut source)
                return "histogram"  #24 (line in Coconut source)
            if _coconut.isinstance(self, UntypedType):  #25 (line in Coconut source)
                return "untyped"  #25 (line in Coconut source)


            raise _coconut.NotImplementedError  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #19 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #19 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #19 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #19 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #19 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #19 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #19 (line in Coconut source)
            if not _coconut_match_check_0:  #21 (line in Coconut source)
                if _coconut_match_args_len == 1:  #21 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #21 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, CounterType):  #21 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is CounterType and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, CounterType, 'CounterType', 0)  #21 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #21 (line in Coconut source)
                            if not _coconut_match_kwargs:  #21 (line in Coconut source)
                                _coconut_match_check_0 = True  #21 (line in Coconut source)
                if _coconut_match_check_0:  #21 (line in Coconut source)

                    return "counter"  #21 (line in Coconut source)

            if not _coconut_match_check_0:  #22 (line in Coconut source)
                if _coconut_match_args_len == 1:  #22 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #22 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, GaugeType):  #22 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is GaugeType and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, GaugeType, 'GaugeType', 0)  #22 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #22 (line in Coconut source)
                            if not _coconut_match_kwargs:  #22 (line in Coconut source)
                                _coconut_match_check_0 = True  #22 (line in Coconut source)
                if _coconut_match_check_0:  #22 (line in Coconut source)

                    return "gauge"  #22 (line in Coconut source)

            if not _coconut_match_check_0:  #23 (line in Coconut source)
                if _coconut_match_args_len == 1:  #23 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #23 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, SummaryType):  #23 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is SummaryType and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, SummaryType, 'SummaryType', 0)  #23 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #23 (line in Coconut source)
                            if not _coconut_match_kwargs:  #23 (line in Coconut source)
                                _coconut_match_check_0 = True  #23 (line in Coconut source)
                if _coconut_match_check_0:  #23 (line in Coconut source)

                    return "summary"  #23 (line in Coconut source)

            if not _coconut_match_check_0:  #24 (line in Coconut source)
                if _coconut_match_args_len == 1:  #24 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #24 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, HistogramType):  #24 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is HistogramType and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, HistogramType, 'HistogramType', 0)  #24 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #24 (line in Coconut source)
                            if not _coconut_match_kwargs:  #24 (line in Coconut source)
                                _coconut_match_check_0 = True  #24 (line in Coconut source)
                if _coconut_match_check_0:  #24 (line in Coconut source)

                    return "histogram"  #24 (line in Coconut source)

            if not _coconut_match_check_0:  #25 (line in Coconut source)
                if _coconut_match_args_len == 1:  #25 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #25 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, UntypedType):  #25 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is UntypedType and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, UntypedType, 'UntypedType', 0)  #25 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #25 (line in Coconut source)
                            if not _coconut_match_kwargs:  #25 (line in Coconut source)
                                _coconut_match_check_0 = True  #25 (line in Coconut source)
                if _coconut_match_check_0:  #25 (line in Coconut source)

                    return "untyped"  #25 (line in Coconut source)



            if _coconut_match_check_0 is False:  #19 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #19 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #8 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SampleType = _coconut.class_named(_coconut_py_str('SampleType'))(_coconut_union_SampleType)  #8 (line in Coconut source)
class CounterType(_coconut_union_SampleType, _coconut.collections.namedtuple("CounterType", ()), _coconut.union_variant):  #12 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ()  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

class GaugeType(_coconut_union_SampleType, _coconut.collections.namedtuple("GaugeType", ()), _coconut.union_variant):  #13 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ()  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

class SummaryType(_coconut_union_SampleType, _coconut.collections.namedtuple("SummaryType", ()), _coconut.union_variant):  #14 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ()  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

class HistogramType(_coconut_union_SampleType, _coconut.collections.namedtuple("HistogramType", ()), _coconut.union_variant):  #15 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ()  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

class UntypedType(_coconut_union_SampleType, _coconut.collections.namedtuple("UntypedType", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)


if TYPE_CHECKING:  #8 (line in Coconut source)
    SampleType: _coconut.typing.TypeAlias = CounterType | GaugeType | SummaryType | HistogramType | UntypedType  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    _coconut_union_SampleType.__union_variants__ = (CounterType, GaugeType, SummaryType, HistogramType, UntypedType)  #8 (line in Coconut source)
    _coconut_union_SampleType.__union__ = _coconut_union_SampleType  #8 (line in Coconut source)
    SampleType = _coconut_union_SampleType  #8 (line in Coconut source)

class Sample(_coconut.NamedTuple("Sample", [("sampleName", 'str'), ("sampleLabels", 'LabelPairs'), ("sampleValue", 'bytes')])):  #28 (line in Coconut source)
    """
    data Sample = Sample Text LabelPairs ByteString
    -- one of the values of a metric when it was collected
    """  #32 (line in Coconut source)


    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('sampleName', 'sampleLabels', 'sampleValue')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        sampleName: str  #28 (line in Coconut source)
        sampleLabels: LabelPairs  #28 (line in Coconut source)
        sampleValue: bytes  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sampleName, sampleLabels, sampleValue,) = _coconut.data_field_getters(3)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sampleName', 'sampleLabels', 'sampleValue'))  #28 (line in Coconut source)

class SampleGroup(_coconut.NamedTuple("SampleGroup", [("sampleInfo", 'Info'), ("sampleType", 'SampleType'), ("samples", '_coconut.typing.Sequence[Sample]')])):  #35 (line in Coconut source)
    """
    data SampleGroup = SampleGroup Info SampleType [Sample]
    -- the values of one metric
    """  #39 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('sampleInfo', 'sampleType', 'samples')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        sampleInfo: Info  #35 (line in Coconut source)
        sampleType: SampleType  #35 (line in Coconut source)
        samples: _coconut.typing.Sequence[Sample]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sampleInfo, sampleType, samples,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sampleInfo', 'sampleType', 'samples'))  #35 (line in Coconut source)

_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #42 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_Metric(_coconut.typing.Tuple['IO[(_coconut.typing.Tuple[_coconut_typevar_S_0, IO[_coconut.typing.Sequence[SampleGroup]]])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #42 (line in Coconut source)
        __match_args__ = ('construct',)  #42 (line in Coconut source)
        def __new__(cls, construct: 'IO[(_coconut.typing.Tuple[_coconut_typevar_S_0, IO[_coconut.typing.Sequence[SampleGroup]]])]'):  #42 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def construct(self) -> 'IO[(_coconut.typing.Tuple[_coconut_typevar_S_0, IO[_coconut.typing.Sequence[SampleGroup]]])]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_Metric(_coconut.NamedTuple("Metric", [("construct", 'IO[(_coconut.typing.Tuple[_coconut_typevar_S_0, IO[_coconut.typing.Sequence[SampleGroup]]])]')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class Metric(_coconut_data_fields_Metric[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #42 (line in Coconut source)
    """
    newtype Metric s = Metric {construct :: IO (s, IO [SampleGroup])}
    -- how to make a new metric: it gives the metric, and an action that
    --  collects its values. Metrics aren't exported until they're registered
    """  #47 (line in Coconut source)


    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('construct',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        construct: IO[(_coconut.typing.Tuple[_coconut_typevar_S_0, IO[_coconut.typing.Sequence[SampleGroup]]])]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (construct,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('construct',))  #42 (line in Coconut source)

__all__ = [  #50 (line in Coconut source)
    "SampleType",  #51 (line in Coconut source)
    "CounterType",  #52 (line in Coconut source)
    "GaugeType",  #53 (line in Coconut source)
    "SummaryType",  #54 (line in Coconut source)
    "HistogramType",  #55 (line in Coconut source)
    "UntypedType",  #56 (line in Coconut source)
    "Sample",  #57 (line in Coconut source)
    "SampleGroup",  #58 (line in Coconut source)
    "Metric"]  #59 (line in Coconut source)
