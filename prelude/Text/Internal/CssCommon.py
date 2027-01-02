#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e1d38e9

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Internal/CssCommon.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Internal.CssCommon (the shakespeare package): colors and sizes, for
templates to put into stylesheets.
"""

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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from fractions import Fraction  #7 (line in Coconut source)

from prelude.base.deriving import Bounded  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Enum  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Text.Internal.Css import CssUrl  #11 (line in Coconut source)
from prelude.Text.Internal.Css import renderCss  #11 (line in Coconut source)
from prelude.Text.Printf import printfString  #12 (line in Coconut source)
from prelude.Text.Shakespeare import RenderUrl  #13 (line in Coconut source)


_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #16 (line in Coconut source)

@_coconut_tco  #19 (line in Coconut source)
def renderCssUrl(render: RenderUrl[_coconut_typevar_U_0], css: CssUrl[_coconut_typevar_U_0]) -> str:  #16 (line in Coconut source)
    """
    renderCssUrl :: (url -> [(Text, Text)] -> Text) -> CssUrl url -> TL.Text
    """  #19 (line in Coconut source)
    return _coconut_tail_call_of(renderCss)(css(render))  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderCssUrl)  #16 (line in Coconut source)


class Color(_coconut.NamedTuple("Color", [("red", 'int'), ("green", 'int'), ("blue", 'int')])):  #23 (line in Coconut source)
    """
    data Color = Color Word8 Word8 Word8
    """  #26 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        red: int  #23 (line in Coconut source)
        green: int  #23 (line in Coconut source)
        blue: int  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue,) = _coconut.data_field_getters(3)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    def __toCss__(self) -> str:  #28 (line in Coconut source)
        _coconut_where_digits_0 = f"{self.red:02X}{self.green:02X}{self.blue:02X}"  #31 (line in Coconut source)


        #: colorRed :: Color
        return ("#" + _coconut_where_digits_0[::2] if _coconut_where_digits_0[::2] == _coconut_where_digits_0[1::2] else "#" + _coconut_where_digits_0)  #29 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue'))  #31 (line in Coconut source)

colorRed = Color(255, 0, 0)  #35 (line in Coconut source)
#: colorBlack :: Color
colorBlack = Color(0, 0, 0)  #37 (line in Coconut source)


@deriving(Ord, Read, Enum, Bounded)  #40 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AbsoluteUnit'))  #41 (line in Coconut source)
class _coconut_union_AbsoluteUnit(_coconut.union_base):  #41 (line in Coconut source)
    """
    data AbsoluteUnit = Centimeter | Inch | Millimeter | Pica | Point
    """  #44 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Centimeter], _coconut.typing.Type[Inch], _coconut.typing.Type[Millimeter], _coconut.typing.Type[Pica], _coconut.typing.Type[Point]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AbsoluteUnit]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('Centimeter', 'Inch', 'Millimeter', 'Pica', 'Point')  #41 (line in Coconut source)
class Centimeter(_coconut_union_AbsoluteUnit, _coconut.collections.namedtuple("Centimeter", ()), _coconut.union_variant):  #45 (line in Coconut source)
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

class Inch(_coconut_union_AbsoluteUnit, _coconut.collections.namedtuple("Inch", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class Millimeter(_coconut_union_AbsoluteUnit, _coconut.collections.namedtuple("Millimeter", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class Pica(_coconut_union_AbsoluteUnit, _coconut.collections.namedtuple("Pica", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class Point(_coconut_union_AbsoluteUnit, _coconut.collections.namedtuple("Point", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)



if TYPE_CHECKING:  #41 (line in Coconut source)
    AbsoluteUnit: _coconut.typing.TypeAlias = Centimeter | Inch | Millimeter | Pica | Point  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_AbsoluteUnit.__union_variants__ = (Centimeter, Inch, Millimeter, Pica, Point)  #41 (line in Coconut source)
    _coconut_union_AbsoluteUnit.__union__ = _coconut_union_AbsoluteUnit  #41 (line in Coconut source)
    AbsoluteUnit = _coconut_union_AbsoluteUnit  #41 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    def _unit(unit: AbsoluteUnit) -> (_coconut.typing.Tuple[Fraction, str]):  #52 (line in Coconut source)
        """How many centimeters a unit is, and its name in CSS."""  #52 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #52 (line in Coconut source)
            if _coconut.isinstance(unit, Centimeter) or _coconut.isinstance(unit, Inch) or _coconut.isinstance(unit, Millimeter) or _coconut.isinstance(unit, Pica) or _coconut.isinstance(unit, Point):  #52 (line in Coconut source)
                pass  #52 (line in Coconut source)
            else:  #52 (line in Coconut source)
                _coconut.match_must_be_total(unit)  #52 (line in Coconut source)
        if _coconut.isinstance(unit, Centimeter):  #55 (line in Coconut source)
            return (Fraction(1), "cm")  #55 (line in Coconut source)
        if _coconut.isinstance(unit, Inch):  #56 (line in Coconut source)
            return (Fraction(254, 100), "in")  #56 (line in Coconut source)
        if _coconut.isinstance(unit, Millimeter):  #57 (line in Coconut source)
            return (Fraction(1, 10), "mm")  #57 (line in Coconut source)
        if _coconut.isinstance(unit, Pica):  #58 (line in Coconut source)
            return (Fraction(254 * 12, 7200), "pc")  #58 (line in Coconut source)
        if _coconut.isinstance(unit, Point):  #59 (line in Coconut source)
            return (Fraction(254, 7200), "pt")  #59 (line in Coconut source)


        raise _coconut.NotImplementedError  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    @_coconut_match_params('1 unit', {"unit": 'AbsoluteUnit', "return": '(_coconut.typing.Tuple[Fraction, str])'})  #52 (line in Coconut source)
    def _unit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)
        """How many centimeters a unit is, and its name in CSS."""  #52 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Centimeter):  #55 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Centimeter, 'Centimeter', 0)  #55 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)

                return (Fraction(1), "cm")  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Inch):  #56 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Inch, 'Inch', 0)  #56 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)

                return (Fraction(254, 100), "in")  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Millimeter):  #57 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Millimeter, 'Millimeter', 0)  #57 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)

                return (Fraction(1, 10), "mm")  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Pica):  #58 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Pica, 'Pica', 0)  #58 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)

                return (Fraction(254 * 12, 7200), "pc")  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Point):  #59 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, Point, 'Point', 0)  #59 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)

                return (Fraction(254, 7200), "pt")  #59 (line in Coconut source)



        if _coconut_match_check_0 is False:  #52 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unit', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)




class _coconut_union_CssSize(_coconut.union_base):  #62 (line in Coconut source)
    """
    The sizes, which all work as numbers: sizes of the same type can be added,
    subtracted, multiplied, divided, and compared, and a number stands for
    that many of them (or for a fraction of 1, for a PercentageSize, or for
    centimeters, for an AbsoluteSize).

        data AbsoluteSize = AbsoluteSize { absoluteSizeUnit :: AbsoluteUnit, absoluteSizeValue :: Rational }
        data PercentageSize = PercentageSize { percentageSizeValue :: Rational }
        newtype EmSize = EmSize Rational
        newtype ExSize = ExSize Rational
        newtype PixelSize = PixelSize Rational
    """  #74 (line in Coconut source)

    __slots__ = ()  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AbsoluteSize], _coconut.typing.Type[PercentageSize], _coconut.typing.Type[EmSize], _coconut.typing.Type[ExSize], _coconut.typing.Type[PixelSize]], ...]]'  #62 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CssSize]]'  #62 (line in Coconut source)
    else:  #62 (line in Coconut source)
        _coconut_union_variants = ('AbsoluteSize', 'PercentageSize', 'EmSize', 'ExSize', 'PixelSize')  #62 (line in Coconut source)

    @_coconut_tco  #87 (line in Coconut source)
    def __str__(self: CssSize) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(T.cast(CssSize, self))  #87 (line in Coconut source)


    def __repr__(self: CssSize) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)
        return str(self)  #89 (line in Coconut source)


    def __show__(self: CssSize) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #91 (line in Coconut source)
        return str(self)  #91 (line in Coconut source)


    def __toCss__(self: CssSize) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #93 (line in Coconut source)
        return str(self)  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __add__(self: CssSize, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
        return _coconut_tail_call_of(_with_numbers)(self, other, (_coconut.operator.add))  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __radd__(self: CssSize, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #97 (line in Coconut source)
        return _coconut_tail_call_of(_with_numbers)(  #97 (line in Coconut source)
            self, other, lambda x, y: y + x)  #98 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __sub__(self: CssSize, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #101 (line in Coconut source)
        return _coconut_tail_call_of(_with_numbers)(self, other, (_coconut_minus))  #101 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def __rsub__(self: CssSize, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
        return _coconut_tail_call_of(_with_numbers)(  #103 (line in Coconut source)
            self, other, lambda x, y: y - x)  #104 (line in Coconut source)


    @_coconut_tco  #107 (line in Coconut source)
    def __mul__(self: CssSize, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
        return _coconut_tail_call_of(_with_numbers)(self, other, (_coconut.operator.mul))  #107 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def __rmul__(self: CssSize, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
        return _coconut_tail_call_of(_with_numbers)(  #109 (line in Coconut source)
            self, other, lambda x, y: y * x)  #110 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __truediv__(self: CssSize, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #113 (line in Coconut source)
        return _coconut_tail_call_of(_with_numbers)(self, other, (_coconut.operator.truediv))  #113 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __rtruediv__(self: CssSize, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
        return _coconut_tail_call_of(_with_numbers)(  #115 (line in Coconut source)
            self, other, lambda x, y: y / x)  #116 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __neg__(self: CssSize) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
        return _coconut_tail_call_of(_with_numbers)(self, 0, lambda x, _: -x)  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __abs__(self: CssSize) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #121 (line in Coconut source)
        return _coconut_tail_call_of(_with_numbers)(self, 0, lambda x, _: abs(x))  #121 (line in Coconut source)


    def __eq__(self: CssSize, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
        return (type(self) is type(other) and self[-1] == other[-1])  #124 (line in Coconut source)


    def __hash__(self: CssSize) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #127 (line in Coconut source)
        return hash((type(self), self[-1]))  #127 (line in Coconut source)


    @_coconut_tco  #129 (line in Coconut source)
    def __lt__(self: CssSize, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(self, other, (_coconut.operator.lt))  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __le__(self: CssSize, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #131 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(self, other, (_coconut.operator.le))  #131 (line in Coconut source)


    @_coconut_tco  #133 (line in Coconut source)
    def __gt__(self: CssSize, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(self, other, (_coconut.operator.gt))  #133 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __ge__(self: CssSize, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #135 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(self, other, (_coconut.operator.ge))  #135 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #62 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CssSize = _coconut.class_named(_coconut_py_str('CssSize'))(_coconut_union_CssSize)  #62 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields_AbsoluteSize(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("AbsoluteSize", [("absoluteSizeUnit", 'AbsoluteUnit'), ("absoluteSizeValue", '_coconut.typing.Union[int, float, Fraction]')])):  #76 (line in Coconut source)
        pass  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    _coconut_data_fields_AbsoluteSize = _coconut.NamedTuple("AbsoluteSize", [("absoluteSizeUnit", 'AbsoluteUnit'), ("absoluteSizeValue", '_coconut.typing.Union[int, float, Fraction]')])  #76 (line in Coconut source)
class AbsoluteSize(_coconut_union_CssSize, _coconut_data_fields_AbsoluteSize, _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('absoluteSizeUnit', 'absoluteSizeValue')  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        absoluteSizeUnit: AbsoluteUnit  #76 (line in Coconut source)
        absoluteSizeValue: _coconut.typing.Union[int, float, Fraction]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (absoluteSizeUnit, absoluteSizeValue,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('absoluteSizeUnit', 'absoluteSizeValue'))  #76 (line in Coconut source)

if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_PercentageSize(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("PercentageSize", [("percentageSizeValue", '_coconut.typing.Union[int, float, Fraction]')])):  #81 (line in Coconut source)
        pass  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_data_fields_PercentageSize = _coconut.NamedTuple("PercentageSize", [("percentageSizeValue", '_coconut.typing.Union[int, float, Fraction]')])  #81 (line in Coconut source)
class PercentageSize(_coconut_union_CssSize, _coconut_data_fields_PercentageSize, _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('percentageSizeValue',)  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        percentageSizeValue: _coconut.typing.Union[int, float, Fraction]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (percentageSizeValue,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('percentageSizeValue',))  #81 (line in Coconut source)
if TYPE_CHECKING:  #82 (line in Coconut source)
    class _coconut_data_fields_EmSize(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("EmSize", [("emSizeValue", '_coconut.typing.Union[int, float, Fraction]')])):  #82 (line in Coconut source)
        pass  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_data_fields_EmSize = _coconut.NamedTuple("EmSize", [("emSizeValue", '_coconut.typing.Union[int, float, Fraction]')])  #82 (line in Coconut source)
class EmSize(_coconut_union_CssSize, _coconut_data_fields_EmSize, _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('emSizeValue',)  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        emSizeValue: _coconut.typing.Union[int, float, Fraction]  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (emSizeValue,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('emSizeValue',))  #82 (line in Coconut source)
if TYPE_CHECKING:  #83 (line in Coconut source)
    class _coconut_data_fields_ExSize(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("ExSize", [("exSizeValue", '_coconut.typing.Union[int, float, Fraction]')])):  #83 (line in Coconut source)
        pass  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    _coconut_data_fields_ExSize = _coconut.NamedTuple("ExSize", [("exSizeValue", '_coconut.typing.Union[int, float, Fraction]')])  #83 (line in Coconut source)
class ExSize(_coconut_union_CssSize, _coconut_data_fields_ExSize, _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('exSizeValue',)  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        exSizeValue: _coconut.typing.Union[int, float, Fraction]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exSizeValue,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exSizeValue',))  #83 (line in Coconut source)
if TYPE_CHECKING:  #84 (line in Coconut source)
    class _coconut_data_fields_PixelSize(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("PixelSize", [("pixelSizeValue", '_coconut.typing.Union[int, float, Fraction]')])):  #84 (line in Coconut source)
        pass  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    _coconut_data_fields_PixelSize = _coconut.NamedTuple("PixelSize", [("pixelSizeValue", '_coconut.typing.Union[int, float, Fraction]')])  #84 (line in Coconut source)
class PixelSize(_coconut_union_CssSize, _coconut_data_fields_PixelSize, _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('pixelSizeValue',)  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        pixelSizeValue: _coconut.typing.Union[int, float, Fraction]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pixelSizeValue,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pixelSizeValue',))  #84 (line in Coconut source)

if TYPE_CHECKING:  #62 (line in Coconut source)
    CssSize: _coconut.typing.TypeAlias = AbsoluteSize | PercentageSize | EmSize | ExSize | PixelSize  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    _coconut_union_CssSize.__union_variants__ = (AbsoluteSize, PercentageSize, EmSize, ExSize, PixelSize)  #62 (line in Coconut source)
    _coconut_union_CssSize.__union__ = _coconut_union_CssSize  #62 (line in Coconut source)
    CssSize = _coconut_union_CssSize  #62 (line in Coconut source)

if TYPE_CHECKING:  #138 (line in Coconut source)
    def _shown(size: CssSize) -> str:  #138 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #138 (line in Coconut source)
            if _coconut.isinstance(size, AbsoluteSize) or _coconut.isinstance(size, PercentageSize) or _coconut.isinstance(size, EmSize) or _coconut.isinstance(size, ExSize) or _coconut.isinstance(size, PixelSize):  #138 (line in Coconut source)
                pass  #138 (line in Coconut source)
            else:  #138 (line in Coconut source)
                _coconut.match_must_be_total(size)  #138 (line in Coconut source)
        if _coconut.isinstance(size, AbsoluteSize):  #140 (line in Coconut source)
            unit = size.absoluteSizeUnit  #140 (line in Coconut source)
            _coconut_case_x_0 = size.absoluteSizeValue  #140 (line in Coconut source)
            _coconut_where_rate_0, _coconut_where_name_0 = _unit(unit)  #142 (line in Coconut source)
            return _number(_coconut_case_x_0 / _coconut_where_rate_0) + _coconut_where_name_0  #141 (line in Coconut source)

        if _coconut.isinstance(size, PercentageSize):  #143 (line in Coconut source)
            _coconut_case_x_1 = size.percentageSizeValue  #143 (line in Coconut source)
            return _number(_coconut_case_x_1 * 100) + "%"  #143 (line in Coconut source)
        if _coconut.isinstance(size, EmSize):  #144 (line in Coconut source)
            _coconut_case_x_2 = size.emSizeValue  #144 (line in Coconut source)
            return _number(_coconut_case_x_2) + "em"  #144 (line in Coconut source)
        if _coconut.isinstance(size, ExSize):  #145 (line in Coconut source)
            _coconut_case_x_3 = size.exSizeValue  #145 (line in Coconut source)
            return _number(_coconut_case_x_3) + "ex"  #145 (line in Coconut source)
        if _coconut.isinstance(size, PixelSize):  #146 (line in Coconut source)
            _coconut_case_x_4 = size.pixelSizeValue  #146 (line in Coconut source)
            return _number(_coconut_case_x_4) + "px"  #146 (line in Coconut source)


        raise _coconut.NotImplementedError  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    @_coconut_match_params('1 size', {"size": 'CssSize', "return": 'str'})  #138 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        if not _coconut_match_check_1:  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, AbsoluteSize):  #140 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is AbsoluteSize and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, AbsoluteSize, 'AbsoluteSize', 2)  #140 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_unit = _coconut_match_temp_11[0]  #140 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[1]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                unit = _coconut_match_set_name_unit  #140 (line in Coconut source)
                x = _coconut_match_set_name_x  #140 (line in Coconut source)

                _coconut_where_rate_0, _coconut_where_name_0 = _unit(unit)  #142 (line in Coconut source)
                return _number(x / _coconut_where_rate_0) + _coconut_where_name_0  #141 (line in Coconut source)


        if not _coconut_match_check_1:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, PercentageSize):  #143 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is PercentageSize and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, PercentageSize, 'PercentageSize', 1)  #143 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #143 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                x = _coconut_match_set_name_x  #143 (line in Coconut source)

                return _number(x * 100) + "%"  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, EmSize):  #144 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is EmSize and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, EmSize, 'EmSize', 1)  #144 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                x = _coconut_match_set_name_x  #144 (line in Coconut source)

                return _number(x) + "em"  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ExSize):  #145 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ExSize and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, ExSize, 'ExSize', 1)  #145 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                x = _coconut_match_set_name_x  #145 (line in Coconut source)

                return _number(x) + "ex"  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, PixelSize):  #146 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is PixelSize and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, PixelSize, 'PixelSize', 1)  #146 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #146 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                x = _coconut_match_set_name_x  #146 (line in Coconut source)

                return _number(x) + "px"  #146 (line in Coconut source)



        if _coconut_match_check_1 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




@_coconut_tco  #149 (line in Coconut source)
def _number(x: _coconut.typing.Union[int, float, Fraction]) -> str:  #149 (line in Coconut source)
    return _coconut_tail_call_of(printfString)("%f", float(x))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #149 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _with_numbers(  #152 (line in Coconut source)
    size: T.Any,  #153 (line in Coconut source)
    other: T.Any,  #154 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #155 (line in Coconut source)
    ) -> T.Any:  #156 (line in Coconut source)
    """A size of the same type (and unit) as the first one."""  #157 (line in Coconut source)
    if type(other) is type(size):  #158 (line in Coconut source)
        return _coconut_tail_call_of(type(size))(*size[:-1], func(size[-1], other[-1]))  #159 (line in Coconut source)
    if (isinstance)(other, (int, float, Fraction)):  #160 (line in Coconut source)
        return _coconut_tail_call_of(type(size))(*size[:-1], func(size[-1], other))  #161 (line in Coconut source)
    return NotImplemented  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_numbers)  #152 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _compared(size: T.Any, other: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> bool:  #165 (line in Coconut source)
    if type(other) is type(size):  #166 (line in Coconut source)
        return _coconut_tail_call_of(func)(size[-1], other[-1])  #166 (line in Coconut source)
    return NotImplemented  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compared)  #165 (line in Coconut source)


def absoluteSize(unit: AbsoluteUnit, value: _coconut.typing.Union[int, float, Fraction]) -> AbsoluteSize:  #170 (line in Coconut source)
    """
    absoluteSize :: AbsoluteUnit -> Rational -> AbsoluteSize
    """  #173 (line in Coconut source)
    return AbsoluteSize(unit, Fraction(value) * _unit(unit)[0])  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absoluteSize)  #170 (line in Coconut source)


def percentageSize(value: _coconut.typing.Union[int, float, Fraction]) -> PercentageSize:  #177 (line in Coconut source)
    """
    percentageSize :: Rational -> PercentageSize
    -- of a percentage: 100 is all of it
    """  #181 (line in Coconut source)
    return PercentageSize(Fraction(value) / 100)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(percentageSize)  #177 (line in Coconut source)


_SIZES: T.Dict[str, _coconut.typing.Callable[[Fraction], CssSize]] = {  #185 (line in Coconut source)
    "cm": _coconut_partial(absoluteSize, Centimeter()),  #186 (line in Coconut source)
    "em": EmSize,  #187 (line in Coconut source)
    "ex": ExSize,  #188 (line in Coconut source)
    "in": _coconut_partial(absoluteSize, Inch()),  #189 (line in Coconut source)
    "mm": _coconut_partial(absoluteSize, Millimeter()),  #190 (line in Coconut source)
    "pc": _coconut_partial(absoluteSize, Pica()),  #191 (line in Coconut source)
    "pt": _coconut_partial(absoluteSize, Point()),  #192 (line in Coconut source)
    "px": PixelSize,  #193 (line in Coconut source)
    "%": percentageSize}  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def mkSize(s: str) -> CssSize:  #198 (line in Coconut source)
    """
    mkSize :: String -> ExpQ
    -- mkSize("1.5em") is EmSize(1.5)
    """  #202 (line in Coconut source)
    _coconut_where_number_0 = s.rstrip("%abcdefghijklmnopqrstuvwxyz ")  #208 (line in Coconut source)
    _coconut_where_unit_0 = s[len(_coconut_where_number_0):]  #209 (line in Coconut source)


    if _coconut_where_unit_0 in _SIZES:  #205 (line in Coconut source)
        return _coconut_tail_call_of(_SIZES[_coconut_where_unit_0])(Fraction(_coconut_where_number_0))  #204 (line in Coconut source)
    return _coconut_tail_call_of(error)("In mkSize, invalid unit: " + _coconut_where_unit_0)  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSize)  #198 (line in Coconut source)


__all__ = [  #212 (line in Coconut source)
    "renderCssUrl",  #213 (line in Coconut source)
    "Color",  #214 (line in Coconut source)
    "colorRed",  #215 (line in Coconut source)
    "colorBlack",  #216 (line in Coconut source)
    "mkSize",  #217 (line in Coconut source)
    "AbsoluteUnit",  #218 (line in Coconut source)
    "Centimeter",  #219 (line in Coconut source)
    "Inch",  #220 (line in Coconut source)
    "Millimeter",  #221 (line in Coconut source)
    "Pica",  #222 (line in Coconut source)
    "Point",  #223 (line in Coconut source)
    "CssSize",  #224 (line in Coconut source)
    "AbsoluteSize",  #225 (line in Coconut source)
    "absoluteSize",  #226 (line in Coconut source)
    "EmSize",  #227 (line in Coconut source)
    "ExSize",  #228 (line in Coconut source)
    "PercentageSize",  #229 (line in Coconut source)
    "percentageSize",  #230 (line in Coconut source)
    "PixelSize"]  #231 (line in Coconut source)
