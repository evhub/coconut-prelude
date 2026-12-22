#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa3f212c2

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../../prelude-source/Data/Text/Lazy/Builder/RealFloat.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Text.Lazy.Builder.RealFloat: floating point numbers as text, for a
Builder.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



from prelude.Numeric import showEFloat  #6 (line in Coconut source)
from prelude.Numeric import showFFloat  #6 (line in Coconut source)
from prelude.Numeric import showGFloat  #6 (line in Coconut source)
from prelude.util import deriving  #7 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import Builder  #9 (line in Coconut source)


class _coconut_union_FPFormat(_coconut.union_base):  #12 (line in Coconut source)
    """
    data FPFormat = Exponent | Fixed | Generic
    -- scientific notation, a plain decimal, or (Generic) whichever show
    --  would use: a plain decimal if 0.1 <= |x| < 10^7
    """  #17 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Exponent], _coconut.typing.Type[Fixed], _coconut.typing.Type[Generic]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FPFormat]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('Exponent', 'Fixed', 'Generic')  #12 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FPFormat'))(_coconut_union_FPFormat)  #12 (line in Coconut source)
class Exponent(_coconut_union_FPFormat, _coconut.collections.namedtuple("Exponent", ()), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

class Fixed(_coconut_union_FPFormat, _coconut.collections.namedtuple("Fixed", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class Generic(_coconut_union_FPFormat, _coconut.collections.namedtuple("Generic", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)



if TYPE_CHECKING:  #12 (line in Coconut source)
    FPFormat = Exponent | Fixed | Generic  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_FPFormat.__union_variants__ = (Exponent, Fixed, Generic)  #12 (line in Coconut source)
    _coconut_union_FPFormat.__union__ = _coconut_union_FPFormat  #12 (line in Coconut source)
    FPFormat = _coconut_union_FPFormat  #12 (line in Coconut source)

deriving("Enum", "Read")(FPFormat)  #23 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    def formatRealFloat(fmt: FPFormat, decs: Maybe[int], x: float) -> Builder:  #26 (line in Coconut source)
        """
    formatRealFloat :: RealFloat a => FPFormat -> Maybe Int -> a -> Builder
    -- with the given number of digits after the decimal point, or as many as
    --  needed
    """  #26 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #26 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(fmt: FPFormat, decs: Maybe[int], x: float) -> None:  #26 (line in Coconut source)
        if _coconut.isinstance(fmt, Exponent) or _coconut.isinstance(fmt, Fixed) or _coconut.isinstance(fmt, Generic):  #26 (line in Coconut source)
            pass  #26 (line in Coconut source)
        else:  #26 (line in Coconut source)
            _coconut.match_must_be_total(fmt)  #26 (line in Coconut source)

else:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    @_coconut_match_params('1 fmt, decs, x', {"fmt": 'FPFormat', "decs": 'Maybe[int]', "x": 'float', "return": 'Builder'})  #31 (line in Coconut source)
    def formatRealFloat(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)
        """
    formatRealFloat :: RealFloat a => FPFormat -> Maybe Int -> a -> Builder
    -- with the given number of digits after the decimal point, or as many as
    --  needed
    """  #26 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #26 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #26 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #26 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #26 (line in Coconut source)
        if TYPE_CHECKING:  #26 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #26 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #26 (line in Coconut source)
        if not _coconut_match_check_0:  #33 (line in Coconut source)
            if not TYPE_CHECKING:  #33 (line in Coconut source)
                _coconut_case_fact_0 = (1 <= _coconut_match_args_len <= 3)  #33 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Exponent)):  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
                _coconut_match_set_name_decs = _coconut_sentinel  #33 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #33 (line in Coconut source)
                if TYPE_CHECKING:  #33 (line in Coconut source)
                    decs = _coconut_sentinel  #33 (line in Coconut source)
                    x = _coconut_sentinel  #33 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #33 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #33 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Exponent):  #33 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_0, Exponent, 'Exponent', 0)  #33 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_1  #33 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #33 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    if _coconut_match_set_name_decs is not _coconut_sentinel:  #33 (line in Coconut source)
                        decs = _coconut_match_set_name_decs  #33 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #33 (line in Coconut source)
                        x = _coconut_match_set_name_x  #33 (line in Coconut source)

            if _coconut_match_check_0:  #33 (line in Coconut source)

                    return _coconut_tail_call_of(Builder)(showEFloat(decs, x)(""))  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Fixed)):  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
                _coconut_match_set_name_decs = _coconut_sentinel  #34 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #34 (line in Coconut source)
                if TYPE_CHECKING:  #34 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #34 (line in Coconut source)
                    decs = _coconut_sentinel  #34 (line in Coconut source)
                    x = _coconut_sentinel  #34 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #34 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #34 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #34 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Fixed):  #34 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_4, Fixed, 'Fixed', 0)  #34 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_5  #34 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #34 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    if _coconut_match_set_name_decs is not _coconut_sentinel:  #34 (line in Coconut source)
                        decs = _coconut_match_set_name_decs  #34 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #34 (line in Coconut source)
                        x = _coconut_match_set_name_x  #34 (line in Coconut source)

            if _coconut_match_check_0:  #34 (line in Coconut source)

                    return _coconut_tail_call_of(Builder)(showFFloat(decs, x)(""))  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Generic)):  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
                _coconut_match_set_name_decs = _coconut_sentinel  #35 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #35 (line in Coconut source)
                if TYPE_CHECKING:  #35 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
                    decs = _coconut_sentinel  #35 (line in Coconut source)
                    x = _coconut_sentinel  #35 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #35 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #35 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Generic):  #35 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_8, Generic, 'Generic', 0)  #35 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_9  #35 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #35 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    if _coconut_match_set_name_decs is not _coconut_sentinel:  #35 (line in Coconut source)
                        decs = _coconut_match_set_name_decs  #35 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #35 (line in Coconut source)
                        x = _coconut_match_set_name_x  #35 (line in Coconut source)

            if _coconut_match_check_0:  #35 (line in Coconut source)

                    return _coconut_tail_call_of(Builder)(showGFloat(decs, x)(""))  #35 (line in Coconut source)



        if _coconut_match_check_0 is False:  #26 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formatRealFloat:', _coconut_match_args)  #26 (line in Coconut source)




@_coconut_tco  #38 (line in Coconut source)
def realFloat(x: float) -> Builder:  #38 (line in Coconut source)
    """
    realFloat :: RealFloat a => a -> Builder
    -- as show writes it
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(formatRealFloat)(Generic(), nothing, x)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realFloat)  #38 (line in Coconut source)


__all__ = ["FPFormat", "Exponent", "Fixed", "Generic", "realFloat", "formatRealFloat"]  #46 (line in Coconut source)
