#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x897a3b39

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Semiring/Tropical.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Semiring.Tropical: the tropical semiring, where plus is the minimum (or
the maximum) and times is mappend. Sums of products in it are shortest (or
longest) paths:

    plus(Tropical(Sum(2)), Tropical(Sum(3))) == Tropical(Sum(2))
    times(Tropical(Sum(2)), Tropical(Sum(3))) == Tropical(Sum(5))

Haskell picks between the two in the type (Tropical 'Maxima a); here it's a
second field, which is Minima() unless it's given: Tropical(x, Maxima()).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import mappend  #15 (line in Coconut source)
from prelude.base.classes import mempty  #15 (line in Coconut source)
from prelude.base.classes import asTypeOf  #15 (line in Coconut source)


class _coconut_union_Extrema(_coconut.union_base):  #18 (line in Coconut source)
    """
    data Extrema = Minima | Maxima
    """  #21 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Minima], _coconut.typing.Type[Maxima]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Extrema]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('Minima', 'Maxima')  #18 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Extrema = _coconut.class_named(_coconut_py_str('Extrema'))(_coconut_union_Extrema)  #18 (line in Coconut source)
class Minima(_coconut_union_Extrema, _coconut.collections.namedtuple("Minima", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class Maxima(_coconut_union_Extrema, _coconut.collections.namedtuple("Maxima", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)



if TYPE_CHECKING:  #18 (line in Coconut source)
    Extrema: _coconut.typing.TypeAlias = Minima | Maxima  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_Extrema.__union_variants__ = (Minima, Maxima)  #18 (line in Coconut source)
    _coconut_union_Extrema.__union__ = _coconut_union_Extrema  #18 (line in Coconut source)
    Extrema = _coconut_union_Extrema  #18 (line in Coconut source)

class _coconut_union_TropicalOf(_coconut.union_base):  #26 (line in Coconut source)
    """
    data Tropical (e :: Extrema) a = Infinity | Tropical a
    -- Infinity is the zero: greater than everything else with Minima, and
    --  less than everything else with Maxima
    """  #31 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Infinity], _coconut.typing.Type[Tropical]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TropicalOf]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('Infinity', 'Tropical')  #26 (line in Coconut source)

    if TYPE_CHECKING:  #38 (line in Coconut source)
        @_coconut_tco  #38 (line in Coconut source)
        def __plus__(self: TropicalOf, other: TropicalOf) -> TropicalOf:  # pyright: ignore[reportGeneralTypeIssues]  #38 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #38 (line in Coconut source)
                if _coconut.isinstance(self, Infinity):  #38 (line in Coconut source)
                    pass  #38 (line in Coconut source)
                elif _coconut.isinstance(self, Tropical):  #38 (line in Coconut source)
                    _coconut.match_unhandled(self)  #38 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = self[1]  #38 (line in Coconut source)
                    if _coconut.isinstance(other, Infinity):  #38 (line in Coconut source)
                        pass  #38 (line in Coconut source)
                    elif _coconut.isinstance(other, Tropical):  #38 (line in Coconut source)
                        _coconut.match_unhandled(other)  #38 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_0, Minima) or _coconut.isinstance(_coconut_exhaustiveness_field_0, Maxima):  #38 (line in Coconut source)
                            pass  #38 (line in Coconut source)
                        else:  #38 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #38 (line in Coconut source)
                    else:  #38 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut.match_unhandled(self)  #38 (line in Coconut source)
                    if _coconut.isinstance(other, Infinity):  #38 (line in Coconut source)
                        pass  #38 (line in Coconut source)
                    else:  #38 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #38 (line in Coconut source)
            if _coconut.isinstance(self, Infinity):  #40 (line in Coconut source)
                return other  #40 (line in Coconut source)
            if _coconut.isinstance(other, Infinity):  #41 (line in Coconut source)
                return self  #41 (line in Coconut source)
            if _coconut.isinstance(self, Tropical) and _coconut.isinstance(self.extremum, Minima) and _coconut.isinstance(other, Tropical) and _coconut.bool():  #42 (line in Coconut source)
                _coconut_case_x_0 = self.x  #42 (line in Coconut source)
                _coconut_case_y_0 = other.x  #42 (line in Coconut source)
                return Tropical(min(_coconut_case_x_0, _coconut_case_y_0), Minima())  #42 (line in Coconut source)
            if _coconut.isinstance(self, Tropical) and _coconut.isinstance(self.extremum, Maxima) and _coconut.isinstance(other, Tropical) and _coconut.bool():  #43 (line in Coconut source)
                _coconut_case_x_1 = self.x  #43 (line in Coconut source)
                _coconut_case_y_1 = other.x  #43 (line in Coconut source)
                return Tropical(max(_coconut_case_x_1, _coconut_case_y_1), Maxima())  #43 (line in Coconut source)

            raise _coconut.NotImplementedError  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        @_coconut_tco  #38 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'TropicalOf', "return": 'TropicalOf'}, classdict=_coconut.locals())  #38 (line in Coconut source)
        def __plus__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #38 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #38 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #40 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Infinity if TYPE_CHECKING or _coconut_type(Infinity) is _coconut_type else _coconut_checkable(Infinity)):  #40 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Infinity, 'Infinity', 1)  #40 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #40 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    other = _coconut_match_set_name_other  #40 (line in Coconut source)

                    return other  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Infinity if TYPE_CHECKING or _coconut_type(Infinity) is _coconut_type else _coconut_checkable(Infinity)):  #41 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Infinity, 'Infinity', 1)  #41 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    self = _coconut_match_set_name_self  #41 (line in Coconut source)

                    return self  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                if not TYPE_CHECKING:  #42 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical))) if _coconut_match_args_len == 2 else False  #42 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical))) if _coconut_case_fact_0 else False  #42 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #42 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #42 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #42 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1]  #42 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical)))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical)))):  #42 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, Tropical, 'Tropical', 2)  #42 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, Tropical, 'Tropical', 2)  #42 (line in Coconut source)
                            if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #42 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_7[0]  #42 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_temp_7[1]  #42 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_8[0]  #42 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_9, Minima):  #42 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Minima and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Minima, 'Minima', 0)  #42 (line in Coconut source)
                                    if _coconut_match_temp_10 is not None:  #42 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                    if _coconut_match_check_0:  #42 (line in Coconut source)
                        x = _coconut_match_set_name_x  #42 (line in Coconut source)
                        y = _coconut_match_set_name_y  #42 (line in Coconut source)

                        return _coconut_tail_call_of(Tropical)(min(x, y), Minima())  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #43 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #43 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #43 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[0]  #43 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1]  #43 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical)))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical)))):  #43 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_11, Tropical, 'Tropical', 2)  #43 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, Tropical, 'Tropical', 2)  #43 (line in Coconut source)
                            if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #43 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_13[0]  #43 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_temp_13[1]  #43 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_14[0]  #43 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_15, Maxima):  #43 (line in Coconut source)
                                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Maxima and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, Maxima, 'Maxima', 0)  #43 (line in Coconut source)
                                    if _coconut_match_temp_16 is not None:  #43 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                    if _coconut_match_check_0:  #43 (line in Coconut source)
                        x = _coconut_match_set_name_x  #43 (line in Coconut source)
                        y = _coconut_match_set_name_y  #43 (line in Coconut source)

                        return _coconut_tail_call_of(Tropical)(max(x, y), Maxima())  #43 (line in Coconut source)


            if _coconut_match_check_0 is False:  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __plus__', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




    if TYPE_CHECKING:  #45 (line in Coconut source)
        @_coconut_tco  #45 (line in Coconut source)
        def __times__(self: TropicalOf, other: TropicalOf) -> TropicalOf:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)

            if _coconut.isinstance(self, Tropical) and _coconut.isinstance(other, Tropical):  #47 (line in Coconut source)
                x = self.x  #47 (line in Coconut source)
                e = self.extremum  #47 (line in Coconut source)
                y = other.x  #47 (line in Coconut source)
                return Tropical(mappend(x, y), e)  #47 (line in Coconut source)
            return Infinity(self.extremum)  #48 (line in Coconut source)

    else:  #45 (line in Coconut source)
        @_coconut_tco  #45 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'TropicalOf', "return": 'TropicalOf'}, classdict=_coconut.locals())  #45 (line in Coconut source)
        def __times__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #45 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #45 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #45 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
            if not _coconut_match_check_1:  #47 (line in Coconut source)
                if _coconut_match_args_len == 2:  #47 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #47 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #47 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_17, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical))) and (_coconut.isinstance(_coconut_match_temp_18, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical))):  #47 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_17, Tropical, 'Tropical', 2)  #47 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, Tropical, 'Tropical', 2)  #47 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #47 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_19[0]  #47 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_19[1]  #47 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_20[0]  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_1 = True  #47 (line in Coconut source)
                if _coconut_match_check_1:  #47 (line in Coconut source)
                    x = _coconut_match_set_name_x  #47 (line in Coconut source)
                    e = _coconut_match_set_name_e  #47 (line in Coconut source)
                    y = _coconut_match_set_name_y  #47 (line in Coconut source)

                    return _coconut_tail_call_of(Tropical)(mappend(x, y), e)  #47 (line in Coconut source)

            if not _coconut_match_check_1:  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_1 = True  #48 (line in Coconut source)
                if _coconut_match_check_1:  #48 (line in Coconut source)
                    self = _coconut_match_set_name_self  #48 (line in Coconut source)

                    return _coconut_tail_call_of(Infinity)(self.extremum)  #48 (line in Coconut source)


            if _coconut_match_check_1 is False:  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __times__', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




    if TYPE_CHECKING:  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        def __fromNatural__(self: TropicalOf, n: int) -> TropicalOf:  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)

            if n == 0:  #52 (line in Coconut source)
                return Infinity(self.extremum)  #52 (line in Coconut source)
            if _coconut.isinstance(self, Tropical):  #53 (line in Coconut source)
                x = self.x  #53 (line in Coconut source)
                e = self.extremum  #53 (line in Coconut source)
                return Tropical((asTypeOf)(mempty, x), e)  #53 (line in Coconut source)
            return Tropical(mempty, self.extremum)  #54 (line in Coconut source)

    else:  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        @_coconut_match_params('2 self, n', {"n": 'int', "return": 'TropicalOf'}, classdict=_coconut.locals())  #50 (line in Coconut source)
        def __fromNatural__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #50 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #50 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #50 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
            if not _coconut_match_check_2:  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                    if _coconut_match_args[1] == 0:  #52 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_args[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_2 = True  #52 (line in Coconut source)
                if _coconut_match_check_2:  #52 (line in Coconut source)
                    self = _coconut_match_set_name_self  #52 (line in Coconut source)

                    return _coconut_tail_call_of(Infinity)(self.extremum)  #52 (line in Coconut source)

            if not _coconut_match_check_2:  #53 (line in Coconut source)
                if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical)):  #53 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, Tropical, 'Tropical', 2)  #53 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #53 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #53 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_22[1]  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_2 = True  #53 (line in Coconut source)
                if _coconut_match_check_2:  #53 (line in Coconut source)
                    x = _coconut_match_set_name_x  #53 (line in Coconut source)
                    e = _coconut_match_set_name_e  #53 (line in Coconut source)

                    return _coconut_tail_call_of(Tropical)((asTypeOf)(mempty, x), e)  #53 (line in Coconut source)

            if not _coconut_match_check_2:  #54 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_2 = True  #54 (line in Coconut source)
                if _coconut_match_check_2:  #54 (line in Coconut source)
                    self = _coconut_match_set_name_self  #54 (line in Coconut source)

                    return _coconut_tail_call_of(Tropical)(mempty, self.extremum)  #54 (line in Coconut source)


            if _coconut_match_check_2 is False:  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fromNatural__', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




    @_coconut_tco  #56 (line in Coconut source)
    def __star__(self: TropicalOf) -> TropicalOf:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return _coconut_tail_call_of(self.__fromNatural__)(1)  #56 (line in Coconut source)


    if TYPE_CHECKING:  #58 (line in Coconut source)
        def __lt__(self: TropicalOf, other: TropicalOf) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)

            if _coconut.isinstance(self, Infinity) and _coconut.isinstance(other, Tropical):  #60 (line in Coconut source)
                _coconut_case_e_0 = self.extremum  #60 (line in Coconut source)
                return (_coconut.isinstance)(_coconut_case_e_0, Maxima)  #60 (line in Coconut source)
            if _coconut.isinstance(self, Tropical) and _coconut.isinstance(other, Infinity):  #61 (line in Coconut source)
                _coconut_case_e_1 = self.extremum  #61 (line in Coconut source)
                return (_coconut.isinstance)(_coconut_case_e_1, Minima)  #61 (line in Coconut source)
            if _coconut.isinstance(self, Tropical) and _coconut.isinstance(other, Tropical):  #62 (line in Coconut source)
                x = self.x  #62 (line in Coconut source)
                y = other.x  #62 (line in Coconut source)
                return x < y  #62 (line in Coconut source)
            return False  #63 (line in Coconut source)


    else:  #58 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'TropicalOf', "return": 'bool'}, classdict=_coconut.locals())  #58 (line in Coconut source)
        def __lt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #58 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #58 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #58 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
            if not _coconut_match_check_3:  #60 (line in Coconut source)
                if _coconut_match_args_len == 2:  #60 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #60 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_23, Infinity if TYPE_CHECKING or _coconut_type(Infinity) is _coconut_type else _coconut_checkable(Infinity))) and (_coconut.isinstance(_coconut_match_temp_24, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical))):  #60 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_23, Infinity, 'Infinity', 1)  #60 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, Tropical, 'Tropical', 2)  #60 (line in Coconut source)
                        if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_26 is not None):  #60 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_25[0]  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_3 = True  #60 (line in Coconut source)
                if _coconut_match_check_3:  #60 (line in Coconut source)
                    e = _coconut_match_set_name_e  #60 (line in Coconut source)

                    return (_coconut.isinstance)(e, Maxima)  #60 (line in Coconut source)

            if not _coconut_match_check_3:  #61 (line in Coconut source)
                if not TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical))) if _coconut_match_args_len == 2 else False  #61 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2:  #61 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #61 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[0]  #61 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[1]  #61 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_27, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical)))) and (_coconut.isinstance(_coconut_match_temp_28, Infinity if TYPE_CHECKING or _coconut_type(Infinity) is _coconut_type else _coconut_checkable(Infinity))):  #61 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_27, Tropical, 'Tropical', 2)  #61 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_28, Infinity, 'Infinity', 1)  #61 (line in Coconut source)
                            if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #61 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_29[1]  #61 (line in Coconut source)
                                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                    _coconut_match_check_3 = True  #61 (line in Coconut source)
                    if _coconut_match_check_3:  #61 (line in Coconut source)
                        e = _coconut_match_set_name_e  #61 (line in Coconut source)

                        return (_coconut.isinstance)(e, Minima)  #61 (line in Coconut source)

            if not _coconut_match_check_3:  #62 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2:  #62 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #62 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_args[0]  #62 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[1]  #62 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical)))) and (_coconut.isinstance(_coconut_match_temp_32, Tropical if TYPE_CHECKING or _coconut_type(Tropical) is _coconut_type else _coconut_checkable(Tropical))):  #62 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_31, Tropical, 'Tropical', 2)  #62 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_32, Tropical, 'Tropical', 2)  #62 (line in Coconut source)
                            if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_34 is not None):  #62 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_33[0]  #62 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_34[0]  #62 (line in Coconut source)
                                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                    _coconut_match_check_3 = True  #62 (line in Coconut source)
                    if _coconut_match_check_3:  #62 (line in Coconut source)
                        x = _coconut_match_set_name_x  #62 (line in Coconut source)
                        y = _coconut_match_set_name_y  #62 (line in Coconut source)

                        return x < y  #62 (line in Coconut source)

            if not _coconut_match_check_3:  #63 (line in Coconut source)
                if _coconut_match_args_len == 2:  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_3 = True  #63 (line in Coconut source)
                if _coconut_match_check_3:  #63 (line in Coconut source)

                    return False  #63 (line in Coconut source)



            if _coconut_match_check_3 is False:  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __lt__', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TropicalOf = _coconut.class_named(_coconut_py_str('TropicalOf'))(_coconut_union_TropicalOf)  #26 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_Infinity(_coconut.data_own.lt, _coconut.NamedTuple("Infinity", [("extremum", 'Extrema')])):  #33 (line in Coconut source)
        pass  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_data_fields_Infinity = _coconut.NamedTuple("Infinity", [("extremum", 'Extrema')])  #33 (line in Coconut source)
@derive_data_methods  #32 (line in Coconut source)
class Infinity(_coconut_union_TropicalOf, _coconut_data_fields_Infinity, _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('extremum',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        extremum: Extrema  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (extremum,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    def __new__(cls, extremum: Extrema=Minima()):  #33 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (extremum,))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #33 (line in Coconut source)
        _field_defaults = {"extremum": __new__.__defaults__[0]}  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('extremum',))  #33 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_Tropical(_coconut.data_own.lt, _coconut.NamedTuple("Tropical", [("x", 'T.Any'), ("extremum", 'Extrema')])):  #35 (line in Coconut source)
        pass  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_data_fields_Tropical = _coconut.NamedTuple("Tropical", [("x", 'T.Any'), ("extremum", 'Extrema')])  #35 (line in Coconut source)
@derive_data_methods  #34 (line in Coconut source)
class Tropical(_coconut_union_TropicalOf, _coconut_data_fields_Tropical, _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('x', 'extremum')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        x: T.Any  #35 (line in Coconut source)
        extremum: Extrema  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, extremum,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    def __new__(cls, x: T.Any, extremum: Extrema=Minima()):  #35 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (x, extremum))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #35 (line in Coconut source)
        _field_defaults = {"extremum": __new__.__defaults__[0]}  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'extremum'))  #35 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    TropicalOf: _coconut.typing.TypeAlias = Infinity | Tropical  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_TropicalOf.__union_variants__ = (Infinity, Tropical)  #26 (line in Coconut source)
    _coconut_union_TropicalOf.__union__ = _coconut_union_TropicalOf  #26 (line in Coconut source)
    TropicalOf = _coconut_union_TropicalOf  #26 (line in Coconut source)

__all__ = ["Extrema", "Minima", "Maxima", "TropicalOf", "Infinity", "Tropical"]  #66 (line in Coconut source)
