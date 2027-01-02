#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc89224be

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Internal/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Internal.Types: what the quick charts take: how big they are, and what's
around them.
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



from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #7 (line in Coconut source)
from prelude.Granite.Color import Color  #8 (line in Coconut source)
from prelude.Granite.Color import paletteColors  #8 (line in Coconut source)
from prelude.Granite.Format import shortly  #9 (line in Coconut source)
from prelude.Granite.Internal.Util import maximum_  #10 (line in Coconut source)
from prelude.Granite.Internal.Util import minimum_  #10 (line in Coconut source)


class _coconut_union_LegendPos(_coconut.union_base):  #13 (line in Coconut source)
    """
    data LegendPos = LegendRight | LegendBottom | LegendNone
    """  #16 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    if TYPE_CHECKING:  #13 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LegendRight], _coconut.typing.Type[LegendBottom], _coconut.typing.Type[LegendNone]], ...]]'  #13 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LegendPos]]'  #13 (line in Coconut source)
    else:  #13 (line in Coconut source)
        _coconut_union_variants = ('LegendRight', 'LegendBottom', 'LegendNone')  #13 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LegendPos = _coconut.class_named(_coconut_py_str('LegendPos'))(_coconut_union_LegendPos)  #13 (line in Coconut source)
class LegendRight(_coconut_union_LegendPos, _coconut.collections.namedtuple("LegendRight", ()), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

class LegendBottom(_coconut_union_LegendPos, _coconut.collections.namedtuple("LegendBottom", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class LegendNone(_coconut_union_LegendPos, _coconut.collections.namedtuple("LegendNone", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)



if TYPE_CHECKING:  #13 (line in Coconut source)
    LegendPos: _coconut.typing.TypeAlias = LegendRight | LegendBottom | LegendNone  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_union_LegendPos.__union_variants__ = (LegendRight, LegendBottom, LegendNone)  #13 (line in Coconut source)
    _coconut_union_LegendPos.__union__ = _coconut_union_LegendPos  #13 (line in Coconut source)
    LegendPos = _coconut_union_LegendPos  #13 (line in Coconut source)

class AxisEnv(_coconut.NamedTuple("AxisEnv", [("domain", '(_coconut.typing.Tuple[float, float])'), ("tickIndex", 'int'), ("tickCount", 'int')])):  #23 (line in Coconut source)
    """
    data AxisEnv = AxisEnv { domain :: (Double, Double), tickIndex, tickCount :: Int }
    -- an axis, and which of its ticks is being labeled
    """  #27 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('domain', 'tickIndex', 'tickCount')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        domain: (_coconut.typing.Tuple[float, float])  #23 (line in Coconut source)
        tickIndex: int  #23 (line in Coconut source)
        tickCount: int  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (domain, tickIndex, tickCount,) = _coconut.data_field_getters(3)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    __record_syntax__ = True  #29 (line in Coconut source)


    #: type LabelFormatter = AxisEnv -> Int -> Double -> Text
    #: -- a label of about so many characters
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('domain', 'tickIndex', 'tickCount'))  #29 (line in Coconut source)

if TYPE_CHECKING:  #34 (line in Coconut source)
    LabelFormatter = _coconut.TypeAliasType("LabelFormatter", '_coconut.typing.Callable[[AxisEnv, int, float], str]')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    LabelFormatter = _coconut_type_alias('LabelFormatter', '_coconut.typing.Callable[[AxisEnv, int, float], str]', _coconut.globals())  #34 (line in Coconut source)



@_coconut_tco  #37 (line in Coconut source)
def fmt(_env: AxisEnv, _width: int, v: float) -> str:  #37 (line in Coconut source)
    """
    fmt :: LabelFormatter
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(shortly)(v)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmt)  #37 (line in Coconut source)


class Plot(_coconut.NamedTuple("Plot", [("widthChars", 'int'), ("heightChars", 'int'), ("leftMargin", 'int'), ("bottomMargin", 'int'), ("titleMargin", 'int'), ("xBounds", '(_coconut.typing.Tuple[Maybe[float], Maybe[float]])'), ("yBounds", '(_coconut.typing.Tuple[Maybe[float], Maybe[float]])'), ("plotTitle", 'str'), ("legendPos", 'LegendPos'), ("colorPalette", '_coconut.typing.Sequence[Color]'), ("xFormatter", 'LabelFormatter'), ("yFormatter", 'LabelFormatter'), ("xNumTicks", 'int'), ("yNumTicks", 'int')])):  #44 (line in Coconut source)
    """
    data Plot = Plot
      { widthChars, heightChars, leftMargin, bottomMargin, titleMargin :: Int
      , xBounds, yBounds :: (Maybe Double, Maybe Double), plotTitle :: Text, legendPos :: LegendPos
      , colorPalette :: [Color], xFormatter, yFormatter :: LabelFormatter, xNumTicks, yNumTicks :: Int }
    """  #65 (line in Coconut source)


    #: defPlot :: Plot
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('widthChars', 'heightChars', 'leftMargin', 'bottomMargin', 'titleMargin', 'xBounds', 'yBounds', 'plotTitle', 'legendPos', 'colorPalette', 'xFormatter', 'yFormatter', 'xNumTicks', 'yNumTicks')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        widthChars: int  #44 (line in Coconut source)
        heightChars: int  #44 (line in Coconut source)
        leftMargin: int  #44 (line in Coconut source)
        bottomMargin: int  #44 (line in Coconut source)
        titleMargin: int  #44 (line in Coconut source)
        xBounds: (_coconut.typing.Tuple[Maybe[float], Maybe[float]])  #44 (line in Coconut source)
        yBounds: (_coconut.typing.Tuple[Maybe[float], Maybe[float]])  #44 (line in Coconut source)
        plotTitle: str  #44 (line in Coconut source)
        legendPos: LegendPos  #44 (line in Coconut source)
        colorPalette: _coconut.typing.Sequence[Color]  #44 (line in Coconut source)
        xFormatter: LabelFormatter  #44 (line in Coconut source)
        yFormatter: LabelFormatter  #44 (line in Coconut source)
        xNumTicks: int  #44 (line in Coconut source)
        yNumTicks: int  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (widthChars, heightChars, leftMargin, bottomMargin, titleMargin, xBounds, yBounds, plotTitle, legendPos, colorPalette, xFormatter, yFormatter, xNumTicks, yNumTicks,) = _coconut.data_field_getters(14)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    def __new__(cls,  #44 (line in Coconut source)
        widthChars: int=60,  #45 (line in Coconut source)
        heightChars: int=20,  #46 (line in Coconut source)
        leftMargin: int=6,  #47 (line in Coconut source)
        bottomMargin: int=2,  #48 (line in Coconut source)
        titleMargin: int=1,  #49 (line in Coconut source)
        xBounds: (_coconut.typing.Tuple[Maybe[float], Maybe[float]])=(nothing, nothing),  #50 (line in Coconut source)
        yBounds: (_coconut.typing.Tuple[Maybe[float], Maybe[float]])=(nothing, nothing),  #51 (line in Coconut source)
        plotTitle: str="",  #52 (line in Coconut source)
        legendPos: LegendPos=LegendRight(),  #53 (line in Coconut source)
        colorPalette: _coconut.typing.Sequence[Color]=paletteColors,  #54 (line in Coconut source)
        xFormatter: LabelFormatter=fmt,  #55 (line in Coconut source)
        yFormatter: LabelFormatter=fmt,  #56 (line in Coconut source)
        xNumTicks: int=3,  #57 (line in Coconut source)
        yNumTicks: int=3):  #58 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (widthChars, heightChars, leftMargin, bottomMargin, titleMargin, xBounds, yBounds, plotTitle, legendPos, colorPalette, xFormatter, yFormatter, xNumTicks, yNumTicks))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13]}  #44 (line in Coconut source)
        _field_defaults = {"widthChars": __new__.__defaults__[0], "heightChars": __new__.__defaults__[1], "leftMargin": __new__.__defaults__[2], "bottomMargin": __new__.__defaults__[3], "titleMargin": __new__.__defaults__[4], "xBounds": __new__.__defaults__[5], "yBounds": __new__.__defaults__[6], "plotTitle": __new__.__defaults__[7], "legendPos": __new__.__defaults__[8], "colorPalette": __new__.__defaults__[9], "xFormatter": __new__.__defaults__[10], "yFormatter": __new__.__defaults__[11], "xNumTicks": __new__.__defaults__[12], "yNumTicks": __new__.__defaults__[13]}  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('widthChars', 'heightChars', 'leftMargin', 'bottomMargin', 'titleMargin', 'xBounds', 'yBounds', 'plotTitle', 'legendPos', 'colorPalette', 'xFormatter', 'yFormatter', 'xNumTicks', 'yNumTicks'))  #44 (line in Coconut source)

defPlot = Plot()  #69 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #72 (line in Coconut source)

def series(name: str, points: _coconut_typevar_A_0) -> (_coconut.typing.Tuple[str, _coconut_typevar_A_0]):  #72 (line in Coconut source)
    """
    series :: Text -> [(Double, Double)] -> (Text, [(Double, Double)])
    """  #75 (line in Coconut source)
    return (name, points)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(series)  #72 (line in Coconut source)


class Bins(_coconut.NamedTuple("Bins", [("nBins", 'int'), ("lo", 'float'), ("hi", 'float')])):  #79 (line in Coconut source)
    """
    data Bins = Bins { nBins :: Int, lo, hi :: Double }
    """  #82 (line in Coconut source)

    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('nBins', 'lo', 'hi')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        nBins: int  #79 (line in Coconut source)
        lo: float  #79 (line in Coconut source)
        hi: float  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nBins, lo, hi,) = _coconut.data_field_getters(3)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    __record_syntax__ = True  #84 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nBins', 'lo', 'hi'))  #84 (line in Coconut source)

def bins(n: int, a: float, b: float) -> Bins:  #87 (line in Coconut source)
    """
    bins :: Int -> Double -> Double -> Bins
    -- so many between two numbers
    """  #91 (line in Coconut source)
    return Bins(max(1, n), min(a, b), max(a, b))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bins)  #87 (line in Coconut source)


def boundsXY(plot: Plot, points: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> (_coconut.typing.Tuple[float, float, float, float]):  #95 (line in Coconut source)
    """
    boundsXY :: Plot -> [(Double, Double)] -> (Double, Double, Double, Double)
    -- from the plot, or else with a little room around the points
    """  #99 (line in Coconut source)
    return (  #100 (line in Coconut source)
        *_bounds(plot.xBounds, [x for x, _ in points]),  #101 (line in Coconut source)
        *_bounds(plot.yBounds, [y for _, y in points]))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundsXY)  #95 (line in Coconut source)


def _bounds(chosen: (_coconut.typing.Tuple[Maybe[float], Maybe[float]]), vs: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[float, float]):  #106 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = minimum_(vs), maximum_(vs)  #108 (line in Coconut source)
    _coconut_where_room_0 = (_coconut_where_high_0 - _coconut_where_low_0) * 0.05 + 1e-9  #109 (line in Coconut source)


    return (fromMaybe(_coconut_where_low_0 - _coconut_where_room_0, chosen[0]), fromMaybe(_coconut_where_high_0 + _coconut_where_room_0, chosen[1]))  #107 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounds)  #106 (line in Coconut source)


__all__ = [  #112 (line in Coconut source)
    "AxisEnv",  #113 (line in Coconut source)
    "Bins",  #114 (line in Coconut source)
    "bins",  #115 (line in Coconut source)
    "boundsXY",  #116 (line in Coconut source)
    "defPlot",  #117 (line in Coconut source)
    "fmt",  #118 (line in Coconut source)
    "LabelFormatter",  #119 (line in Coconut source)
    "LegendBottom",  #120 (line in Coconut source)
    "LegendNone",  #121 (line in Coconut source)
    "LegendPos",  #122 (line in Coconut source)
    "LegendRight",  #123 (line in Coconut source)
    "Plot",  #124 (line in Coconut source)
    "series"]  #125 (line in Coconut source)
