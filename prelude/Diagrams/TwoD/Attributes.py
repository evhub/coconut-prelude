#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1075abc8

# Compiled with Coconut version 3.4.0-post_dev142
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



class GradientStop(_coconut.NamedTuple("GradientStop", [("color", 'AlphaColour'), ("fraction", 'float')])):  #31 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_SpreadMethod = _coconut.class_named(_coconut_py_str('SpreadMethod'))(_coconut_union_SpreadMethod)  #50 (line in Coconut source)
class GradPad(_coconut_union_SpreadMethod, _coconut.collections.namedtuple("GradPad", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)



if TYPE_CHECKING:  #50 (line in Coconut source)
    SpreadMethod: _coconut.typing.TypeAlias = GradPad | GradReflect | GradRepeat  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_SpreadMethod.__union_variants__ = (GradPad, GradReflect, GradRepeat)  #50 (line in Coconut source)
    _coconut_union_SpreadMethod.__union__ = _coconut_union_SpreadMethod  #50 (line in Coconut source)
    SpreadMethod = _coconut_union_SpreadMethod  #50 (line in Coconut source)

class LGradient(_coconut.NamedTuple("LGradient", [("stops", 'T.List[GradientStop]'), ("start", 'Point'), ("end", 'Point'), ("trans", 'Transformation'), ("spreadMethod", 'SpreadMethod')])):  #61 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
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
        return _coconut_tail_call_of(self._replace)(  #73 (line in Coconut source)
            trans=t.__mappend__(self.trans))  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stops', 'start', 'end', 'trans', 'spreadMethod'))  #73 (line in Coconut source)

class RGradient(_coconut.NamedTuple("RGradient", [("stops", 'T.List[GradientStop]'), ("center0", 'Point'), ("radius0", 'float'), ("center1", 'Point'), ("radius1", 'float'), ("trans", 'Transformation'), ("spreadMethod", 'SpreadMethod')])):  #78 (line in Coconut source)
    """
    data RGradient n
        = RGradient {_rGradStops, _rGradCenter0, _rGradRadius0, _rGradCenter1, _rGradRadius1, _rGradTrans, _rGradSpreadMethod}
    -- from one circle to another
    """  #91 (line in Coconut source)

    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('stops', 'center0', 'radius0', 'center1', 'radius1', 'trans', 'spreadMethod')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        stops: T.List[GradientStop]  #78 (line in Coconut source)
        center0: Point  #78 (line in Coconut source)
        radius0: float  #78 (line in Coconut source)
        center1: Point  #78 (line in Coconut source)
        radius1: float  #78 (line in Coconut source)
        trans: Transformation  #78 (line in Coconut source)
        spreadMethod: SpreadMethod  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stops, center0, radius0, center1, radius1, trans, spreadMethod,) = _coconut.data_field_getters(7)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    def __new__(cls,  #78 (line in Coconut source)
        stops: T.List[GradientStop],  #79 (line in Coconut source)
        center0: Point=p2(0, 0),  #80 (line in Coconut source)
        radius0: float=0,  #81 (line in Coconut source)
        center1: Point=p2(0, 0),  #82 (line in Coconut source)
        radius1: float=0.5,  #83 (line in Coconut source)
        trans: Transformation=identity,  #84 (line in Coconut source)
        spreadMethod: SpreadMethod=GradPad()):  #85 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (stops, center0, radius0, center1, radius1, trans, spreadMethod))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5]}  #78 (line in Coconut source)
        _field_defaults = {"center0": __new__.__defaults__[0], "radius0": __new__.__defaults__[1], "center1": __new__.__defaults__[2], "radius1": __new__.__defaults__[3], "trans": __new__.__defaults__[4], "spreadMethod": __new__.__defaults__[5]}  #78 (line in Coconut source)

    @_coconut_tco  #93 (line in Coconut source)
    def __transform__(self, t: Transformation) -> RGradient:  #93 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #93 (line in Coconut source)
            trans=t.__mappend__(self.trans))  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stops', 'center0', 'radius0', 'center1', 'radius1', 'trans', 'spreadMethod'))  #93 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def _field(name: str) -> T.Any:  #98 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #98 (line in Coconut source)
        lambda x: getattr(x, name), lambda x, value: x._replace(**{name: value}))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #98 (line in Coconut source)


lGradStops = _field("stops")  #103 (line in Coconut source)
lGradStart = _field("start")  #104 (line in Coconut source)
lGradEnd = _field("end")  #105 (line in Coconut source)
lGradTrans = _field("trans")  #106 (line in Coconut source)
lGradSpreadMethod = _field("spreadMethod")  #107 (line in Coconut source)

rGradStops = _field("stops")  #109 (line in Coconut source)
rGradCenter0 = _field("center0")  #110 (line in Coconut source)
rGradRadius0 = _field("radius0")  #111 (line in Coconut source)
rGradCenter1 = _field("center1")  #112 (line in Coconut source)
rGradRadius1 = _field("radius1")  #113 (line in Coconut source)
rGradTrans = _field("trans")  #114 (line in Coconut source)
rGradSpreadMethod = _field("spreadMethod")  #115 (line in Coconut source)


class _coconut_union_Texture(_coconut.union_base):  #118 (line in Coconut source)
    """
    data Texture n = SC SomeColor | LG (LGradient n) | RG (RGradient n)
    """  #121 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SC], _coconut.typing.Type[LG], _coconut.typing.Type[RG]], ...]]'  #118 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Texture]]'  #118 (line in Coconut source)
    else:  #118 (line in Coconut source)
        _coconut_union_variants = ('SC', 'LG', 'RG')  #118 (line in Coconut source)

    if TYPE_CHECKING:  #126 (line in Coconut source)
        def __transform__(self: Texture, t: Transformation) -> Texture:  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #126 (line in Coconut source)
                if _coconut.isinstance(self, SC) or _coconut.isinstance(self, LG) or _coconut.isinstance(self, RG):  #126 (line in Coconut source)
                    pass  #126 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #126 (line in Coconut source)
            if _coconut.isinstance(self, SC):  #128 (line in Coconut source)
                _coconut_case_self_0 = self  #128 (line in Coconut source)
                return _coconut_case_self_0  #128 (line in Coconut source)
            if _coconut.isinstance(self, LG):  #129 (line in Coconut source)
                _coconut_case_g_0 = self.gradient  #129 (line in Coconut source)
                return LG(_coconut_case_g_0.__transform__(t))  #129 (line in Coconut source)
            if _coconut.isinstance(self, RG):  #130 (line in Coconut source)
                _coconut_case_g_1 = self.gradient  #130 (line in Coconut source)
                return RG(_coconut_case_g_1.__transform__(t))  #130 (line in Coconut source)


            #: _SC :: Prism' (Texture n) (AlphaColour Double)
            #: _LG :: Prism' (Texture n) (LGradient n)
            #: _RG :: Prism' (Texture n) (RGradient n)
            raise _coconut.NotImplementedError  #126 (line in Coconut source)
    else:  #126 (line in Coconut source)
        @_coconut_match_params('0 self, t', {"t": 'Transformation', "return": 'Texture'}, classdict=_coconut.locals())  #126 (line in Coconut source)
        def __transform__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #126 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #126 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #126 (line in Coconut source)
            if not _coconut_match_check_0:  #128 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #128 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #128 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SC):  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    self = _coconut_match_set_name_self  #128 (line in Coconut source)

                    return self  #128 (line in Coconut source)

            if not _coconut_match_check_0:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #129 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #129 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, LG):  #129 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is LG and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, LG, 'LG', 1)  #129 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_2  #129 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #129 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_3[0]  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_0 = True  #129 (line in Coconut source)
                if _coconut_match_check_0:  #129 (line in Coconut source)
                    g = _coconut_match_set_name_g  #129 (line in Coconut source)
                    t = _coconut_match_set_name_t  #129 (line in Coconut source)

                    return LG(g.__transform__(t))  #129 (line in Coconut source)

            if not _coconut_match_check_0:  #130 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #130 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #130 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, RG):  #130 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is RG and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, RG, 'RG', 1)  #130 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_5  #130 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #130 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_6[0]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    g = _coconut_match_set_name_g  #130 (line in Coconut source)
                    t = _coconut_match_set_name_t  #130 (line in Coconut source)

                    return RG(g.__transform__(t))  #130 (line in Coconut source)






            if _coconut_match_check_0 is False:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __transform__', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #118 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Texture = _coconut.class_named(_coconut_py_str('Texture'))(_coconut_union_Texture)  #118 (line in Coconut source)
class SC(_coconut_union_Texture, _coconut.NamedTuple("SC", [("color", 'AlphaColour')]), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('color',)  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        color: AlphaColour  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color,) = _coconut.data_field_getters(1)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color',))  #122 (line in Coconut source)
class LG(_coconut_union_Texture, _coconut.NamedTuple("LG", [("gradient", 'LGradient')]), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('gradient',)  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        gradient: LGradient  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gradient,) = _coconut.data_field_getters(1)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gradient',))  #123 (line in Coconut source)
class RG(_coconut_union_Texture, _coconut.NamedTuple("RG", [("gradient", 'RGradient')]), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('gradient',)  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        gradient: RGradient  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gradient,) = _coconut.data_field_getters(1)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gradient',))  #124 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    Texture: _coconut.typing.TypeAlias = SC | LG | RG  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    _coconut_union_Texture.__union_variants__ = (SC, LG, RG)  #118 (line in Coconut source)
    _coconut_union_Texture.__union__ = _coconut_union_Texture  #118 (line in Coconut source)
    Texture = _coconut_union_Texture  #118 (line in Coconut source)

_SC = prism_(lambda c: solid(c), lambda x: Just(x.color) if (_coconut.isinstance)(x, SC) else nothing)  #136 (line in Coconut source)
_LG = prism_(LG, lambda x: Just(x.gradient) if (_coconut.isinstance)(x, LG) else nothing)  #137 (line in Coconut source)
_RG = prism_(RG, lambda x: Just(x.gradient) if (_coconut.isinstance)(x, RG) else nothing)  #138 (line in Coconut source)


def solid(c: AnyColour) -> Texture:  #141 (line in Coconut source)
    """
    solid :: Color a => a -> Texture n
    """  #144 (line in Coconut source)
    return SC(toAlphaColour(c))  #145 (line in Coconut source)


#: defaultLG, defaultRG :: Texture n
#: -- without any stops
if not TYPE_CHECKING: _coconut_lazy_annotate_def(solid)  #141 (line in Coconut source)


defaultLG: Texture = LG(LGradient([]))  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)
defaultRG: Texture = RG(RGradient([]))  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


def mkLinearGradient(  #154 (line in Coconut source)
    stops: T.List[GradientStop],  #155 (line in Coconut source)
    start: Point,  #156 (line in Coconut source)
    end: Point,  #157 (line in Coconut source)
    spread: SpreadMethod  #158 (line in Coconut source)
    ) -> Texture:  #159 (line in Coconut source)
    """
    mkLinearGradient :: [GradientStop n] -> Point V2 n -> Point V2 n -> SpreadMethod -> Texture n
    """  #162 (line in Coconut source)
    return LG(LGradient(stops, start, end, identity, spread))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLinearGradient)  #154 (line in Coconut source)


def mkRadialGradient(  #166 (line in Coconut source)
    stops: T.List[GradientStop],  #167 (line in Coconut source)
    c0: Point,  #168 (line in Coconut source)
    r0: float,  #169 (line in Coconut source)
    c1: Point,  #170 (line in Coconut source)
    r1: float,  #171 (line in Coconut source)
    spread: SpreadMethod  #172 (line in Coconut source)
    ) -> Texture:  #173 (line in Coconut source)
    """
    mkRadialGradient :: [GradientStop n] -> Point V2 n -> n -> Point V2 n -> n -> SpreadMethod -> Texture n
    """  #176 (line in Coconut source)
    return RG(RGradient(stops, c0, r0, c1, r1, identity, spread))  #177 (line in Coconut source)


# lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRadialGradient)  #166 (line in Coconut source)


class LineTexture(_coconut.NamedTuple("LineTexture", [("getLineTexture", 'Texture')]), Innermost):  #183 (line in Coconut source)
    """
    newtype LineTexture n = LineTexture (Last (Texture n))
    """  #186 (line in Coconut source)

    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('getLineTexture',)  #183 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #183 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #183 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        getLineTexture: Texture  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLineTexture,) = _coconut.data_field_getters(1)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #183 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #183 (line in Coconut source)
        __iter_getitem__ = None  #183 (line in Coconut source)

    def __transform__(self, t: Transformation) -> LineTexture:  #188 (line in Coconut source)
        return LineTexture(  #188 (line in Coconut source)
            self.getLineTexture.__transform__(t))  #189 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLineTexture',))  #188 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def lineTexture(texture: Texture, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #193 (line in Coconut source)
    """
    lineTexture :: HasStyle a => Texture n -> a -> a
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(applyTAttr)(LineTexture(texture), x)  #197 (line in Coconut source)


#: _lineTexture :: Lens' (Style V2 n) (Texture n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineTexture)  #193 (line in Coconut source)


_lineTexture = (  #201 (line in Coconut source)
    _coconut_forward_compose(non(solid(black)),  #204 (line in Coconut source)
    mapping(iso(((lambda _coconut_obj: _coconut_obj.getLineTexture) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineTexture")), LineTexture)),  #203 (line in Coconut source)
    atTAttr(LineTexture)))  #202 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #208 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def lineColor(c: AnyColour, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #208 (line in Coconut source)
    """
    lineColor :: (Color c, HasStyle a) => c -> a -> a
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(lineTexture)(solid(c), x)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineColor)  #208 (line in Coconut source)


lc = lineColor  #215 (line in Coconut source)
lcA = lineColor  #216 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def lineLGradient(gradient: LGradient, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #219 (line in Coconut source)
    """
    lineLGradient :: HasStyle a => LGradient n -> a -> a
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(lineTexture)(LG(gradient), x)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineLGradient)  #219 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def lineRGradient(gradient: RGradient, x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #226 (line in Coconut source)
    """
    lineRGradient :: HasStyle a => RGradient n -> a -> a
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(lineTexture)(RG(gradient), x)  #230 (line in Coconut source)


# the insides of loops:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineRGradient)  #226 (line in Coconut source)


class FillTexture(_coconut.NamedTuple("FillTexture", [("texture", 'Recommend_[Texture]')])):  #236 (line in Coconut source)
    """
    newtype FillTexture n = FillTexture (Recommend (Last (Texture n)))
    """  #239 (line in Coconut source)

    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ('texture',)  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        texture: Recommend_[Texture]  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (texture,) = _coconut.data_field_getters(1)  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)

    def __mappend__(self, other: FillTexture) -> FillTexture:  #241 (line in Coconut source)
        return (self  #242 (line in Coconut source)
            if (isinstance)(self.texture, Commit) and (isinstance)(other.texture, Recommend)  #243 (line in Coconut source)
            else other)  #244 (line in Coconut source)


    if TYPE_CHECKING:  #247 (line in Coconut source)
        def __transform__(self, t: Transformation) -> FillTexture:  #247 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #247 (line in Coconut source)
                if _coconut.isinstance(self, _coconut.unhandled_data_type(FillTexture, 1)[0] or FillTexture):  #247 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(FillTexture)(self))[0]  #247 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Recommend, 1)[0] or Recommend) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Commit, 1)[0] or Commit):  #247 (line in Coconut source)
                        pass  #247 (line in Coconut source)
                    else:  #247 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #247 (line in Coconut source)
                else:  #247 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #247 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, FillTexture, 'FillTexture', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Recommend, 'Recommend', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, FillTexture, 'FillTexture', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Commit, 'Commit', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
            if _coconut.isinstance(self, FillTexture) and _coconut.bool():  #249 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(FillTexture)(self))[0]  #249 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Recommend)  #249 (line in Coconut source)
                _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Recommend)(_coconut_case_item_0))[0]  #249 (line in Coconut source)
                return FillTexture(Recommend(_coconut_case_x_0.__transform__(t)))  #249 (line in Coconut source)
            if _coconut.isinstance(self, FillTexture) and _coconut.bool():  #250 (line in Coconut source)
                _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(FillTexture)(self))[0]  #250 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Commit)  #250 (line in Coconut source)
                _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Commit)(_coconut_case_item_1))[0]  #250 (line in Coconut source)
                return FillTexture(Commit(_coconut_case_x_1.__transform__(t)))  #250 (line in Coconut source)


            raise _coconut.NotImplementedError  #247 (line in Coconut source)
    else:  #247 (line in Coconut source)
        @_coconut_match_params('1 self, t', {"t": 'Transformation', "return": 'FillTexture'}, classdict=_coconut.locals())  #247 (line in Coconut source)
        def __transform__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #247 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #247 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #247 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #247 (line in Coconut source)
            if not TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_sentinel  #247 (line in Coconut source)
            if not _coconut_match_check_1:  #249 (line in Coconut source)
                if not TYPE_CHECKING:  #249 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], FillTexture)) if 1 <= _coconut_match_args_len <= 2 else False  #249 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #249 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #249 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #249 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, FillTexture)):  #249 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_8, FillTexture, 'FillTexture', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_9  #249 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #249 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_temp_7[0]  #249 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_10, Recommend if TYPE_CHECKING or _coconut_type(Recommend) is _coconut_type else _coconut_checkable(Recommend)):  #249 (line in Coconut source)
                                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Recommend, 'Recommend', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                                    if _coconut_match_temp_11 is not None:  #249 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #249 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                                            _coconut_match_check_1 = True  #249 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #249 (line in Coconut source)
                                        _coconut_match_check_1 = None  #249 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Recommend, 'Recommend', 1, ())  #249 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #249 (line in Coconut source)
                                _coconut_match_check_1 = None  #249 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_8, FillTexture, 'FillTexture', 1, ())  #249 (line in Coconut source)
                    if _coconut_match_check_1:  #249 (line in Coconut source)
                        x = _coconut_match_set_name_x  #249 (line in Coconut source)
                        t = _coconut_match_set_name_t  #249 (line in Coconut source)

                        return FillTexture(Recommend(x.__transform__(t)))  #249 (line in Coconut source)

            if not _coconut_match_check_1:  #250 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #250 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[0]  #250 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #250 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, FillTexture)):  #250 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, FillTexture, 'FillTexture', 1) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #250 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_13  #250 (line in Coconut source)
                            if _coconut_match_temp_14 is not None:  #250 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_temp_14[0]  #250 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_15, Commit if TYPE_CHECKING or _coconut_type(Commit) is _coconut_type else _coconut_checkable(Commit)):  #250 (line in Coconut source)
                                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Commit, 'Commit', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
                                    if _coconut_match_temp_16 is not None:  #250 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #250 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                                            _coconut_match_check_1 = True  #250 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #250 (line in Coconut source)
                                        _coconut_match_check_1 = None  #250 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_15, Commit, 'Commit', 1, ())  #250 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #250 (line in Coconut source)
                                _coconut_match_check_1 = None  #250 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_12, FillTexture, 'FillTexture', 1, ())  #250 (line in Coconut source)
                    if _coconut_match_check_1:  #250 (line in Coconut source)
                        x = _coconut_match_set_name_x  #250 (line in Coconut source)
                        t = _coconut_match_set_name_t  #250 (line in Coconut source)

                        return FillTexture(Commit(x.__transform__(t)))  #250 (line in Coconut source)



            if not _coconut_match_check_1:  #247 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __transform__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #247 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('texture',))  #250 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def getFillTexture(texture: FillTexture) -> Texture:  #253 (line in Coconut source)
    """
    getFillTexture :: FillTexture n -> Texture n
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(getRecommend)(texture.texture)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFillTexture)  #253 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #263 (line in Coconut source)
def fillTexture(texture: Texture, x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #260 (line in Coconut source)
    """
    fillTexture :: HasStyle a => Texture n -> a -> a
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(applyTAttr)(FillTexture(Commit(texture)), x)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillTexture)  #260 (line in Coconut source)


_clear = solid(transparent)  #267 (line in Coconut source)

#: _fillTextureR :: Lens' (Style V2 n) (Recommend (Texture n))
_fillTextureR = _coconut_forward_compose(anon(  #270 (line in Coconut source)
    Commit(_clear), lambda x: x == Recommend(_clear)),  #271 (line in Coconut source)
    mapping(iso(((lambda _coconut_obj: _coconut_obj.texture) if TYPE_CHECKING else _coconut.operator.attrgetter("texture")), FillTexture)), atTAttr(FillTexture))  #270 (line in Coconut source)

#: _fillTexture :: Lens' (Style V2 n) (Texture n)
_fillTexture = _coconut_forward_compose(iso(getRecommend, Commit), _fillTextureR)  #275 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def fillColor(c: AnyColour, x: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #278 (line in Coconut source)
    """
    fillColor :: (Color c, HasStyle a) => c -> a -> a
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(fillTexture)(solid(c), x)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillColor)  #278 (line in Coconut source)


fc = fillColor  #285 (line in Coconut source)
fcA = fillColor  #286 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #289 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def recommendFillColor(c: AnyColour, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #289 (line in Coconut source)
    """
    recommendFillColor :: (Color c, HasStyle a) => c -> a -> a
    -- which any other colour takes the place of
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(applyTAttr)(FillTexture(Recommend(solid(c))), x)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recommendFillColor)  #289 (line in Coconut source)


__all__ = [  #297 (line in Coconut source)
    "AnyColour",  #298 (line in Coconut source)
    "GradientStop",  #299 (line in Coconut source)
    "stopColor",  #300 (line in Coconut source)
    "stopFraction",  #301 (line in Coconut source)
    "mkStops",  #302 (line in Coconut source)
    "SpreadMethod",  #303 (line in Coconut source)
    "GradPad",  #304 (line in Coconut source)
    "GradReflect",  #305 (line in Coconut source)
    "GradRepeat",  #306 (line in Coconut source)
    "LGradient",  #307 (line in Coconut source)
    "lGradStops",  #308 (line in Coconut source)
    "lGradStart",  #309 (line in Coconut source)
    "lGradEnd",  #310 (line in Coconut source)
    "lGradTrans",  #311 (line in Coconut source)
    "lGradSpreadMethod",  #312 (line in Coconut source)
    "RGradient",  #313 (line in Coconut source)
    "rGradStops",  #314 (line in Coconut source)
    "rGradCenter0",  #315 (line in Coconut source)
    "rGradRadius0",  #316 (line in Coconut source)
    "rGradCenter1",  #317 (line in Coconut source)
    "rGradRadius1",  #318 (line in Coconut source)
    "rGradTrans",  #319 (line in Coconut source)
    "rGradSpreadMethod",  #320 (line in Coconut source)
    "Texture",  #321 (line in Coconut source)
    "SC",  #322 (line in Coconut source)
    "LG",  #323 (line in Coconut source)
    "RG",  #324 (line in Coconut source)
    "_SC",  #325 (line in Coconut source)
    "_LG",  #326 (line in Coconut source)
    "_RG",  #327 (line in Coconut source)
    "solid",  #328 (line in Coconut source)
    "defaultLG",  #329 (line in Coconut source)
    "defaultRG",  #330 (line in Coconut source)
    "mkLinearGradient",  #331 (line in Coconut source)
    "mkRadialGradient",  #332 (line in Coconut source)
    "LineTexture",  #333 (line in Coconut source)
    "lineTexture",  #334 (line in Coconut source)
    "_lineTexture",  #335 (line in Coconut source)
    "lineColor",  #336 (line in Coconut source)
    "lc",  #337 (line in Coconut source)
    "lcA",  #338 (line in Coconut source)
    "lineLGradient",  #339 (line in Coconut source)
    "lineRGradient",  #340 (line in Coconut source)
    "FillTexture",  #341 (line in Coconut source)
    "getFillTexture",  #342 (line in Coconut source)
    "fillTexture",  #343 (line in Coconut source)
    "_fillTexture",  #344 (line in Coconut source)
    "_fillTextureR",  #345 (line in Coconut source)
    "fillColor",  #346 (line in Coconut source)
    "fc",  #347 (line in Coconut source)
    "fcA",  #348 (line in Coconut source)
    "recommendFillColor"]  #349 (line in Coconut source)
