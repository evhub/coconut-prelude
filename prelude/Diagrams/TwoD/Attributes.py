#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe1166c49

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Attributes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Attributes (the diagrams-lib package): what lines and the
insides of loops are drawn with: a colour, or a gradient.

    circle(1) |> fc$(orange) |> lc$(blue)
    square(1) |> fillTexture$(mkLinearGradient(
        mkStops([(red, 0, 1), (yellow, 1, 1)]), p2(-0.5, 0), p2(0.5, 0), GradPad()
    ))

Lines are black, and loops aren't filled, if nothing's said about them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.Control.Lens.Iso import anon  #15 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #15 (line in Coconut source)
from prelude.Control.Lens.Iso import mapping  #15 (line in Coconut source)
from prelude.Control.Lens.Iso import non  #15 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #16 (line in Coconut source)
from prelude.Control.Lens.Prism import prism_  #17 (line in Coconut source)
from prelude.Data.Colour import AlphaColour  #18 (line in Coconut source)
from prelude.Data.Colour import Colour  #18 (line in Coconut source)
from prelude.Data.Colour import black  #18 (line in Coconut source)
from prelude.Data.Colour import transparent  #18 (line in Coconut source)
from prelude.Data.Colour import withOpacity  #18 (line in Coconut source)
from prelude.Data.Monoid.Recommend import Commit  #19 (line in Coconut source)
from prelude.Data.Monoid.Recommend import Recommend  #19 (line in Coconut source)
from prelude.Data.Monoid.Recommend import Recommend_  #19 (line in Coconut source)
from prelude.Data.Monoid.Recommend import getRecommend  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Diagrams.Attributes import Innermost  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import toAlphaColour  #21 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyTAttr  #22 (line in Coconut source)
from prelude.Diagrams.Core.Style import atTAttr  #22 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #23 (line in Coconut source)
from prelude.Diagrams.Core.Transform import identity  #23 (line in Coconut source)
from prelude.Diagrams.TwoD.Types import p2  #24 (line in Coconut source)
from prelude.Linear.Affine import Point  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    AnyColour = _coconut.TypeAliasType("AnyColour", '_coconut.typing.Union[Colour, AlphaColour]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    AnyColour = _coconut_type_alias('AnyColour', '_coconut.typing.Union[Colour, AlphaColour]', _coconut.globals())  #28 (line in Coconut source)



class GradientStop(_coconut.typing.NamedTuple("GradientStop", [("color", 'AlphaColour'), ("fraction", 'float')])):  #31 (line in Coconut source)
    """
    data GradientStop d = GradientStop {_stopColor :: SomeColor, _stopFraction :: d}
    -- a colour, and how far along a gradient it is, from 0 to 1
    """  #35 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('color', 'fraction')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        color: AlphaColour  #31 (line in Coconut source)
        fraction: float  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color, fraction,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color', 'fraction'))  #31 (line in Coconut source)

stopColor = lens(((lambda _coconut_obj: _coconut_obj.color) if TYPE_CHECKING else _coconut.operator.attrgetter("color")), lambda stop, c: stop._replace(color=toAlphaColour(c)))  #38 (line in Coconut source)
stopFraction = lens(((lambda _coconut_obj: _coconut_obj.fraction) if TYPE_CHECKING else _coconut.operator.attrgetter("fraction")), lambda stop, t: stop._replace(fraction=t))  #39 (line in Coconut source)


def mkStops(stops: _coconut.typing.Iterable[(_coconut.typing.Tuple[Colour, float, float])]) -> T.List[GradientStop]:  #42 (line in Coconut source)
    """
    mkStops :: [(Colour Double, d, Double)] -> [GradientStop d]
    -- from colours, where they are, and how opaque they are there
    """  #46 (line in Coconut source)
    return [GradientStop((withOpacity)(c, alpha), t) for c, t, alpha in stops]  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStops)  #42 (line in Coconut source)


class _coconut_union_SpreadMethod(_coconut.union_base):  #50 (line in Coconut source)
    """
    data SpreadMethod
    -- what's after the end of a gradient: the last colour, the gradient
    --  again but backwards, or the gradient again
    """  #55 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GradPad], _coconut.typing.Type[GradReflect], _coconut.typing.Type[GradRepeat]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SpreadMethod]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('GradPad', 'GradReflect', 'GradRepeat')  #50 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SpreadMethod'))(_coconut_union_SpreadMethod)  #50 (line in Coconut source)
class GradPad(_coconut_union_SpreadMethod, _coconut.collections.namedtuple("GradPad", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class GradReflect(_coconut_union_SpreadMethod, _coconut.collections.namedtuple("GradReflect", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class GradRepeat(_coconut_union_SpreadMethod, _coconut.collections.namedtuple("GradRepeat", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)



if TYPE_CHECKING:  #50 (line in Coconut source)
    SpreadMethod = GradPad | GradReflect | GradRepeat  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_SpreadMethod.__union_variants__ = (GradPad, GradReflect, GradRepeat)  #50 (line in Coconut source)
    _coconut_union_SpreadMethod.__union__ = _coconut_union_SpreadMethod  #50 (line in Coconut source)
    SpreadMethod = _coconut_union_SpreadMethod  #50 (line in Coconut source)

class LGradient(_coconut.typing.NamedTuple("LGradient", [("stops", 'T.List[GradientStop]'), ("start", 'Point'), ("end", 'Point'), ("trans", 'Transformation'), ("spreadMethod", 'SpreadMethod')])):  #61 (line in Coconut source)
    """
    data LGradient n = LGradient {_lGradStops, _lGradStart, _lGradEnd, _lGradTrans, _lGradSpreadMethod}
    -- along a line
    """  #71 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('stops', 'start', 'end', 'trans', 'spreadMethod')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        stops: T.List[GradientStop]  #61 (line in Coconut source)
        start: Point  #61 (line in Coconut source)
        end: Point  #61 (line in Coconut source)
        trans: Transformation  #61 (line in Coconut source)
        spreadMethod: SpreadMethod  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stops, start, end, trans, spreadMethod,) = _coconut.data_field_getters(5)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    def __new__(cls,  #61 (line in Coconut source)
        stops: T.List[GradientStop],  #62 (line in Coconut source)
        start: Point=p2(-0.5, 0),  #63 (line in Coconut source)
        end: Point=p2(0.5, 0),  #64 (line in Coconut source)
        trans: Transformation=identity,  #65 (line in Coconut source)
        spreadMethod: SpreadMethod=GradPad()):  #66 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (stops, start, end, trans, spreadMethod))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #61 (line in Coconut source)
        _field_defaults = {"start": __new__.__defaults__[0], "end": __new__.__defaults__[1], "trans": __new__.__defaults__[2], "spreadMethod": __new__.__defaults__[3]}  #61 (line in Coconut source)

    @_coconut_tco  #73 (line in Coconut source)
    def __transform__(self, t: Transformation) -> LGradient:  #73 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(trans=t.__mappend__(self.trans))  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stops', 'start', 'end', 'trans', 'spreadMethod'))  #73 (line in Coconut source)

class RGradient(_coconut.typing.NamedTuple("RGradient", [("stops", 'T.List[GradientStop]'), ("center0", 'Point'), ("radius0", 'float'), ("center1", 'Point'), ("radius1", 'float'), ("trans", 'Transformation'), ("spreadMethod", 'SpreadMethod')])):  #76 (line in Coconut source)
    """
    data RGradient n
        = RGradient {_rGradStops, _rGradCenter0, _rGradRadius0, _rGradCenter1, _rGradRadius1, _rGradTrans, _rGradSpreadMethod}
    -- from one circle to another
    """  #89 (line in Coconut source)

    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('stops', 'center0', 'radius0', 'center1', 'radius1', 'trans', 'spreadMethod')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        stops: T.List[GradientStop]  #76 (line in Coconut source)
        center0: Point  #76 (line in Coconut source)
        radius0: float  #76 (line in Coconut source)
        center1: Point  #76 (line in Coconut source)
        radius1: float  #76 (line in Coconut source)
        trans: Transformation  #76 (line in Coconut source)
        spreadMethod: SpreadMethod  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stops, center0, radius0, center1, radius1, trans, spreadMethod,) = _coconut.data_field_getters(7)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    def __new__(cls,  #76 (line in Coconut source)
        stops: T.List[GradientStop],  #77 (line in Coconut source)
        center0: Point=p2(0, 0),  #78 (line in Coconut source)
        radius0: float=0,  #79 (line in Coconut source)
        center1: Point=p2(0, 0),  #80 (line in Coconut source)
        radius1: float=0.5,  #81 (line in Coconut source)
        trans: Transformation=identity,  #82 (line in Coconut source)
        spreadMethod: SpreadMethod=GradPad()):  #83 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (stops, center0, radius0, center1, radius1, trans, spreadMethod))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5]}  #76 (line in Coconut source)
        _field_defaults = {"center0": __new__.__defaults__[0], "radius0": __new__.__defaults__[1], "center1": __new__.__defaults__[2], "radius1": __new__.__defaults__[3], "trans": __new__.__defaults__[4], "spreadMethod": __new__.__defaults__[5]}  #76 (line in Coconut source)

    @_coconut_tco  #91 (line in Coconut source)
    def __transform__(self, t: Transformation) -> RGradient:  #91 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(trans=t.__mappend__(self.trans))  #91 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stops', 'center0', 'radius0', 'center1', 'radius1', 'trans', 'spreadMethod'))  #91 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def _field(name: str) -> T.Any:  #94 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda x: getattr(x, name), lambda x, value: x._replace(**{name: value}))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #94 (line in Coconut source)


lGradStops = _field("stops")  #97 (line in Coconut source)
lGradStart = _field("start")  #98 (line in Coconut source)
lGradEnd = _field("end")  #99 (line in Coconut source)
lGradTrans = _field("trans")  #100 (line in Coconut source)
lGradSpreadMethod = _field("spreadMethod")  #101 (line in Coconut source)

rGradStops = _field("stops")  #103 (line in Coconut source)
rGradCenter0 = _field("center0")  #104 (line in Coconut source)
rGradRadius0 = _field("radius0")  #105 (line in Coconut source)
rGradCenter1 = _field("center1")  #106 (line in Coconut source)
rGradRadius1 = _field("radius1")  #107 (line in Coconut source)
rGradTrans = _field("trans")  #108 (line in Coconut source)
rGradSpreadMethod = _field("spreadMethod")  #109 (line in Coconut source)


class _coconut_union_Texture(_coconut.union_base):  #112 (line in Coconut source)
    """
    data Texture n = SC SomeColor | LG (LGradient n) | RG (RGradient n)
    """  #115 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SC], _coconut.typing.Type[LG], _coconut.typing.Type[RG]], ...]]'  #112 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Texture]]'  #112 (line in Coconut source)
    else:  #112 (line in Coconut source)
        _coconut_union_variants = ('SC', 'LG', 'RG')  #112 (line in Coconut source)

    if TYPE_CHECKING:  #120 (line in Coconut source)
        def __transform__(self: Texture, t: Transformation) -> Texture:  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)

            if _coconut.isinstance(self, SC):  #122 (line in Coconut source)
                _coconut_case_self_0 = self  #122 (line in Coconut source)
                return _coconut_case_self_0  #122 (line in Coconut source)
            if _coconut.isinstance(self, LG):  #123 (line in Coconut source)
                _coconut_case_g_0 = self.gradient  #123 (line in Coconut source)
                return LG(_coconut_case_g_0.__transform__(t))  #123 (line in Coconut source)
            if _coconut.isinstance(self, RG):  #124 (line in Coconut source)
                _coconut_case_g_1 = self.gradient  #124 (line in Coconut source)
                return RG(_coconut_case_g_1.__transform__(t))  #124 (line in Coconut source)


#: _SC :: Prism' (Texture n) (AlphaColour Double)
#: _LG :: Prism' (Texture n) (LGradient n)
#: _RG :: Prism' (Texture n) (RGradient n)
            raise _coconut.NotImplementedError  #120 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: Texture, t: Transformation) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            if _coconut.isinstance(self, SC) or _coconut.isinstance(self, LG) or _coconut.isinstance(self, RG):  #120 (line in Coconut source)
                pass  #120 (line in Coconut source)
            else:  #120 (line in Coconut source)
                _coconut.match_must_be_total(self)  #120 (line in Coconut source)

    else:  #120 (line in Coconut source)
        @_coconut_match_params('0 self, t', {"t": 'Transformation', "return": 'Texture'}, classdict=_coconut.locals())  #120 (line in Coconut source)
        def __transform__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #120 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #120 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
            if not _coconut_match_check_0:  #122 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #122 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #122 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SC):  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
                if _coconut_match_check_0:  #122 (line in Coconut source)
                    self = _coconut_match_set_name_self  #122 (line in Coconut source)

                    return self  #122 (line in Coconut source)

            if not _coconut_match_check_0:  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #123 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #123 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, LG):  #123 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is LG and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, LG, 'LG', 1)  #123 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_2  #123 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #123 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_3[0]  #123 (line in Coconut source)
                            if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                _coconut_match_check_0 = True  #123 (line in Coconut source)
                if _coconut_match_check_0:  #123 (line in Coconut source)
                    g = _coconut_match_set_name_g  #123 (line in Coconut source)
                    t = _coconut_match_set_name_t  #123 (line in Coconut source)

                    return LG(g.__transform__(t))  #123 (line in Coconut source)

            if not _coconut_match_check_0:  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #124 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #124 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, RG):  #124 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is RG and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, RG, 'RG', 1)  #124 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_5  #124 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #124 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_6[0]  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_0 = True  #124 (line in Coconut source)
                if _coconut_match_check_0:  #124 (line in Coconut source)
                    g = _coconut_match_set_name_g  #124 (line in Coconut source)
                    t = _coconut_match_set_name_t  #124 (line in Coconut source)

                    return RG(g.__transform__(t))  #124 (line in Coconut source)






            if _coconut_match_check_0 is False:  #120 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __transform__:', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #112 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Texture'))(_coconut_union_Texture)  #112 (line in Coconut source)
class SC(_coconut_union_Texture, _coconut.typing.NamedTuple("SC", [("color", 'AlphaColour')]), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('color',)  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        color: AlphaColour  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color',))  #116 (line in Coconut source)
class LG(_coconut_union_Texture, _coconut.typing.NamedTuple("LG", [("gradient", 'LGradient')]), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('gradient',)  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        gradient: LGradient  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gradient,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gradient',))  #117 (line in Coconut source)
class RG(_coconut_union_Texture, _coconut.typing.NamedTuple("RG", [("gradient", 'RGradient')]), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('gradient',)  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        gradient: RGradient  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gradient,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gradient',))  #118 (line in Coconut source)
if TYPE_CHECKING:  #112 (line in Coconut source)
    Texture = SC | LG | RG  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    _coconut_union_Texture.__union_variants__ = (SC, LG, RG)  #112 (line in Coconut source)
    _coconut_union_Texture.__union__ = _coconut_union_Texture  #112 (line in Coconut source)
    Texture = _coconut_union_Texture  #112 (line in Coconut source)

_SC = prism_(lambda c: solid(c), lambda x: Just(x.color) if (isinstance)(x, SC) else nothing)  #130 (line in Coconut source)
_LG = prism_(LG, lambda x: Just(x.gradient) if (isinstance)(x, LG) else nothing)  #131 (line in Coconut source)
_RG = prism_(RG, lambda x: Just(x.gradient) if (isinstance)(x, RG) else nothing)  #132 (line in Coconut source)


def solid(c: AnyColour) -> Texture:  #135 (line in Coconut source)
    """
    solid :: Color a => a -> Texture n
    """  #138 (line in Coconut source)
    return SC(toAlphaColour(c))  #139 (line in Coconut source)


#: defaultLG, defaultRG :: Texture n
#: -- without any stops
if not TYPE_CHECKING: _coconut_lazy_annotate_def(solid)  #135 (line in Coconut source)


defaultLG: Texture = LG(LGradient([]))  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)
defaultRG: Texture = RG(RGradient([]))  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


def mkLinearGradient(stops: T.List[GradientStop], start: Point, end: Point, spread: SpreadMethod) -> Texture:  #148 (line in Coconut source)
    """
    mkLinearGradient :: [GradientStop n] -> Point V2 n -> Point V2 n -> SpreadMethod -> Texture n
    """  #151 (line in Coconut source)
    return LG(LGradient(stops, start, end, identity, spread))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLinearGradient)  #148 (line in Coconut source)


def mkRadialGradient(  #155 (line in Coconut source)
    stops: T.List[GradientStop], c0: Point, r0: float, c1: Point, r1: float, spread: SpreadMethod  #156 (line in Coconut source)
    ) -> Texture:  #157 (line in Coconut source)
    """
    mkRadialGradient :: [GradientStop n] -> Point V2 n -> n -> Point V2 n -> n -> SpreadMethod -> Texture n
    """  #160 (line in Coconut source)
    return RG(RGradient(stops, c0, r0, c1, r1, identity, spread))  #161 (line in Coconut source)


# lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRadialGradient)  #155 (line in Coconut source)


class LineTexture(_coconut.typing.NamedTuple("LineTexture", [("getLineTexture", 'Texture')]), Innermost):  #167 (line in Coconut source)
    """
    newtype LineTexture n = LineTexture (Last (Texture n))
    """  #170 (line in Coconut source)

    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('getLineTexture',)  #167 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #167 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #167 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        getLineTexture: Texture  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLineTexture,) = _coconut.data_field_getters(1)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)

    def __transform__(self, t: Transformation) -> LineTexture:  #172 (line in Coconut source)
        return LineTexture(self.getLineTexture.__transform__(t))  #172 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLineTexture',))  #172 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def lineTexture(texture: Texture, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #175 (line in Coconut source)
    """
    lineTexture :: HasStyle a => Texture n -> a -> a
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(applyTAttr)(LineTexture(texture), x)  #179 (line in Coconut source)


#: _lineTexture :: Lens' (Style V2 n) (Texture n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineTexture)  #175 (line in Coconut source)


_lineTexture = _coconut_forward_compose(non(solid(black)), mapping(iso(((lambda _coconut_obj: _coconut_obj.getLineTexture) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineTexture")), LineTexture)), atTAttr(LineTexture))  #183 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def lineColor(c: AnyColour, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #186 (line in Coconut source)
    """
    lineColor :: (Color c, HasStyle a) => c -> a -> a
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(lineTexture)(solid(c), x)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineColor)  #186 (line in Coconut source)


lc = lineColor  #193 (line in Coconut source)
lcA = lineColor  #194 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def lineLGradient(gradient: LGradient, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #197 (line in Coconut source)
    """
    lineLGradient :: HasStyle a => LGradient n -> a -> a
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(lineTexture)(LG(gradient), x)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineLGradient)  #197 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def lineRGradient(gradient: RGradient, x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #204 (line in Coconut source)
    """
    lineRGradient :: HasStyle a => RGradient n -> a -> a
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(lineTexture)(RG(gradient), x)  #208 (line in Coconut source)


# the insides of loops:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineRGradient)  #204 (line in Coconut source)


class FillTexture(_coconut.typing.NamedTuple("FillTexture", [("texture", 'Recommend_[Texture]')])):  #214 (line in Coconut source)
    """
    newtype FillTexture n = FillTexture (Recommend (Last (Texture n)))
    """  #217 (line in Coconut source)

    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('texture',)  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        texture: Recommend_[Texture]  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (texture,) = _coconut.data_field_getters(1)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)

    def __mappend__(self, other: FillTexture) -> FillTexture:  #219 (line in Coconut source)
        return self if (isinstance)(self.texture, Commit) and (isinstance)(other.texture, Recommend) else other  #220 (line in Coconut source)


    if TYPE_CHECKING:  #222 (line in Coconut source)
        def __transform__(self, t: Transformation) -> FillTexture:  #222 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, FillTexture, 'FillTexture', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Recommend, 'Recommend', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, FillTexture, 'FillTexture', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Commit, 'Commit', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
            if _coconut.isinstance(self, FillTexture) and _coconut.bool():  #224 (line in Coconut source)
                _coconut_case_item_0 = _coconut.fields_of(FillTexture)(self)[0]  #224 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Recommend)  #224 (line in Coconut source)
                _coconut_case_x_0 = _coconut.fields_of(Recommend)(_coconut_case_item_0)[0]  #224 (line in Coconut source)
                return FillTexture(Recommend(_coconut_case_x_0.__transform__(t)))  #224 (line in Coconut source)
            if _coconut.isinstance(self, FillTexture) and _coconut.bool():  #225 (line in Coconut source)
                _coconut_case_item_1 = _coconut.fields_of(FillTexture)(self)[0]  #225 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Commit)  #225 (line in Coconut source)
                _coconut_case_x_1 = _coconut.fields_of(Commit)(_coconut_case_item_1)[0]  #225 (line in Coconut source)
                return FillTexture(Commit(_coconut_case_x_1.__transform__(t)))  #225 (line in Coconut source)


            raise _coconut.NotImplementedError  #222 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self, t: Transformation) -> None:  #222 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(FillTexture, 1)[0] or FillTexture):  #222 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(FillTexture)(self)[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Recommend, 1)[0] or Recommend) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Commit, 1)[0] or Commit):  #222 (line in Coconut source)
                    pass  #222 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #222 (line in Coconut source)
            else:  #222 (line in Coconut source)
                _coconut.match_must_be_total(self)  #222 (line in Coconut source)

    else:  #222 (line in Coconut source)
        @_coconut_match_params('1 self, t', {"t": 'Transformation', "return": 'FillTexture'}, classdict=_coconut.locals())  #222 (line in Coconut source)
        def __transform__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #222 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #222 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #222 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #222 (line in Coconut source)
            if not _coconut_match_check_1:  #224 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #224 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #224 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, FillTexture):  #224 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, FillTexture, 'FillTexture', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_8  #224 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #224 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #224 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, Recommend):  #224 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Recommend, 'Recommend', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                                if _coconut_match_temp_11 is not None:  #224 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_11[0]  #224 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #224 (line in Coconut source)
                                        _coconut_match_check_1 = True  #224 (line in Coconut source)
                if _coconut_match_check_1:  #224 (line in Coconut source)
                    x = _coconut_match_set_name_x  #224 (line in Coconut source)
                    t = _coconut_match_set_name_t  #224 (line in Coconut source)

                    return FillTexture(Recommend(x.__transform__(t)))  #224 (line in Coconut source)

            if not _coconut_match_check_1:  #225 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #225 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #225 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #225 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, FillTexture):  #225 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, FillTexture, 'FillTexture', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_13  #225 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #225 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #225 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_15, Commit):  #225 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Commit, 'Commit', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                                if _coconut_match_temp_16 is not None:  #225 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_16[0]  #225 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #225 (line in Coconut source)
                                        _coconut_match_check_1 = True  #225 (line in Coconut source)
                if _coconut_match_check_1:  #225 (line in Coconut source)
                    x = _coconut_match_set_name_x  #225 (line in Coconut source)
                    t = _coconut_match_set_name_t  #225 (line in Coconut source)

                    return FillTexture(Commit(x.__transform__(t)))  #225 (line in Coconut source)



            if _coconut_match_check_1 is False:  #222 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __transform__:', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('texture',))  #225 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def getFillTexture(texture: FillTexture) -> Texture:  #228 (line in Coconut source)
    """
    getFillTexture :: FillTexture n -> Texture n
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(getRecommend)(texture.texture)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFillTexture)  #228 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def fillTexture(texture: Texture, x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #235 (line in Coconut source)
    """
    fillTexture :: HasStyle a => Texture n -> a -> a
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(applyTAttr)(FillTexture(Commit(texture)), x)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillTexture)  #235 (line in Coconut source)


_clear = solid(transparent)  #242 (line in Coconut source)

#: _fillTextureR :: Lens' (Style V2 n) (Recommend (Texture n))
_fillTextureR = _coconut_forward_compose(anon(  #245 (line in Coconut source)
    Commit(_clear), lambda x: x == Recommend(_clear)),  #246 (line in Coconut source)
    mapping(iso(((lambda _coconut_obj: _coconut_obj.texture) if TYPE_CHECKING else _coconut.operator.attrgetter("texture")), FillTexture)), atTAttr(FillTexture))  #245 (line in Coconut source)

#: _fillTexture :: Lens' (Style V2 n) (Texture n)
_fillTexture = _coconut_forward_compose(iso(getRecommend, Commit), _fillTextureR)  #250 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def fillColor(c: AnyColour, x: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #253 (line in Coconut source)
    """
    fillColor :: (Color c, HasStyle a) => c -> a -> a
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(fillTexture)(solid(c), x)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillColor)  #253 (line in Coconut source)


fc = fillColor  #260 (line in Coconut source)
fcA = fillColor  #261 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def recommendFillColor(c: AnyColour, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #264 (line in Coconut source)
    """
    recommendFillColor :: (Color c, HasStyle a) => c -> a -> a
    -- which any other colour takes the place of
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(applyTAttr)(FillTexture(Recommend(solid(c))), x)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recommendFillColor)  #264 (line in Coconut source)


__all__ = [  #272 (line in Coconut source)
    "AnyColour",  #273 (line in Coconut source)
    "GradientStop",  #274 (line in Coconut source)
    "stopColor",  #275 (line in Coconut source)
    "stopFraction",  #276 (line in Coconut source)
    "mkStops",  #277 (line in Coconut source)
    "SpreadMethod",  #278 (line in Coconut source)
    "GradPad",  #279 (line in Coconut source)
    "GradReflect",  #280 (line in Coconut source)
    "GradRepeat",  #281 (line in Coconut source)
    "LGradient",  #282 (line in Coconut source)
    "lGradStops",  #283 (line in Coconut source)
    "lGradStart",  #284 (line in Coconut source)
    "lGradEnd",  #285 (line in Coconut source)
    "lGradTrans",  #286 (line in Coconut source)
    "lGradSpreadMethod",  #287 (line in Coconut source)
    "RGradient",  #288 (line in Coconut source)
    "rGradStops",  #289 (line in Coconut source)
    "rGradCenter0",  #290 (line in Coconut source)
    "rGradRadius0",  #291 (line in Coconut source)
    "rGradCenter1",  #292 (line in Coconut source)
    "rGradRadius1",  #293 (line in Coconut source)
    "rGradTrans",  #294 (line in Coconut source)
    "rGradSpreadMethod",  #295 (line in Coconut source)
    "Texture",  #296 (line in Coconut source)
    "SC",  #297 (line in Coconut source)
    "LG",  #298 (line in Coconut source)
    "RG",  #299 (line in Coconut source)
    "_SC",  #300 (line in Coconut source)
    "_LG",  #301 (line in Coconut source)
    "_RG",  #302 (line in Coconut source)
    "solid",  #303 (line in Coconut source)
    "defaultLG",  #304 (line in Coconut source)
    "defaultRG",  #305 (line in Coconut source)
    "mkLinearGradient",  #306 (line in Coconut source)
    "mkRadialGradient",  #307 (line in Coconut source)
    "LineTexture",  #308 (line in Coconut source)
    "lineTexture",  #309 (line in Coconut source)
    "_lineTexture",  #310 (line in Coconut source)
    "lineColor",  #311 (line in Coconut source)
    "lc",  #312 (line in Coconut source)
    "lcA",  #313 (line in Coconut source)
    "lineLGradient",  #314 (line in Coconut source)
    "lineRGradient",  #315 (line in Coconut source)
    "FillTexture",  #316 (line in Coconut source)
    "getFillTexture",  #317 (line in Coconut source)
    "fillTexture",  #318 (line in Coconut source)
    "_fillTexture",  #319 (line in Coconut source)
    "_fillTextureR",  #320 (line in Coconut source)
    "fillColor",  #321 (line in Coconut source)
    "fc",  #322 (line in Coconut source)
    "fcA",  #323 (line in Coconut source)
    "recommendFillColor"]  #324 (line in Coconut source)
