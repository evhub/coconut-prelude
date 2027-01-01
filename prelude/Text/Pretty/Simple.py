#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd3464284

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Pretty/Simple.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Pretty.Simple (the pretty-simple package): shows values over several
lines, indented, and in color on a terminal.

    pPrint([Just((1, "hello")), nothing])
    # [ Just
    #     ( 1
    #     , "hello"
    #     )
    # , Nothing
    # ]

It works on what show makes, so it's for anything that has it, and pPrintString
does the same for any text with quotes and brackets, such as JSON.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)
import re as _re  #18 (line in Coconut source)

from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.show import show  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Prettyprinter import AvailablePerLine  #24 (line in Coconut source)
from prelude.Prettyprinter import Doc  #24 (line in Coconut source)
from prelude.Prettyprinter import LayoutOptions  #24 (line in Coconut source)
from prelude.Prettyprinter import SAnnPush  #24 (line in Coconut source)
from prelude.Prettyprinter import SimpleDoc  #24 (line in Coconut source)
from prelude.Prettyprinter import SimpleDocStream  #24 (line in Coconut source)
from prelude.Prettyprinter import annotate  #24 (line in Coconut source)
from prelude.Prettyprinter import concatWith  #24 (line in Coconut source)
from prelude.Prettyprinter import enclose  #24 (line in Coconut source)
from prelude.Prettyprinter import group  #24 (line in Coconut source)
from prelude.Prettyprinter import hcat  #24 (line in Coconut source)
from prelude.Prettyprinter import indent  #24 (line in Coconut source)
from prelude.Prettyprinter import layoutSmart  #24 (line in Coconut source)
from prelude.Prettyprinter import line  #24 (line in Coconut source)
from prelude.Prettyprinter import line_  #24 (line in Coconut source)
from prelude.Prettyprinter import nest  #24 (line in Coconut source)
from prelude.Prettyprinter import pretty  #24 (line in Coconut source)
from prelude.Prettyprinter import reAnnotateS  #24 (line in Coconut source)
from prelude.Prettyprinter import removeTrailingWhitespace  #24 (line in Coconut source)
from prelude.Prettyprinter import space  #24 (line in Coconut source)
from prelude.Prettyprinter import unAnnotateS  #24 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import AnsiStyle  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Black  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Blue  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Color  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Cyan  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Green  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Magenta  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Red  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import White  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Yellow  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import bold  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import color as _ansi_color  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import colorDull as _ansi_dull  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import italicized  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import renderIO  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import renderStrict  #47 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import underlined  #47 (line in Coconut source)
from prelude.System.IO import Handle  #66 (line in Coconut source)
from prelude.System.IO import hIsTerminalDevice  #66 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #66 (line in Coconut source)
from prelude.System.IO import stdout  #66 (line in Coconut source)
from prelude.Text.Read import readMaybe  #67 (line in Coconut source)


# Colors:


class _coconut_union_Intensity(_coconut.union_base):  #73 (line in Coconut source)
    """
    data Intensity = Vivid | Dull
    """  #76 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Vivid], _coconut.typing.Type[Dull]], ...]]'  #73 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Intensity]]'  #73 (line in Coconut source)
    else:  #73 (line in Coconut source)
        _coconut_union_variants = ('Vivid', 'Dull')  #73 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Intensity = _coconut.class_named(_coconut_py_str('Intensity'))(_coconut_union_Intensity)  #73 (line in Coconut source)
class Vivid(_coconut_union_Intensity, _coconut.collections.namedtuple("Vivid", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class Dull(_coconut_union_Intensity, _coconut.collections.namedtuple("Dull", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)



if TYPE_CHECKING:  #73 (line in Coconut source)
    Intensity: _coconut.typing.TypeAlias = Vivid | Dull  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _coconut_union_Intensity.__union_variants__ = (Vivid, Dull)  #73 (line in Coconut source)
    _coconut_union_Intensity.__union__ = _coconut_union_Intensity  #73 (line in Coconut source)
    Intensity = _coconut_union_Intensity  #73 (line in Coconut source)

class Style(_coconut.NamedTuple("Style", [("styleColor", 'Maybe[(_coconut.typing.Tuple[Color, Intensity])]'), ("styleBold", 'bool'), ("styleItalic", 'bool'), ("styleUnderlined", 'bool')])):  #81 (line in Coconut source)
    """
    data Style = Style
      { styleColor :: Maybe (Color, Intensity), styleBold :: Bool, styleItalic :: Bool, styleUnderlined :: Bool }
    """  #90 (line in Coconut source)


    #: colorNull :: Style
    #: -- text as it is
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('styleColor', 'styleBold', 'styleItalic', 'styleUnderlined')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        styleColor: Maybe[(_coconut.typing.Tuple[Color, Intensity])]  #81 (line in Coconut source)
        styleBold: bool  #81 (line in Coconut source)
        styleItalic: bool  #81 (line in Coconut source)
        styleUnderlined: bool  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (styleColor, styleBold, styleItalic, styleUnderlined,) = _coconut.data_field_getters(4)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    def __new__(cls,  #81 (line in Coconut source)
        styleColor: Maybe[(_coconut.typing.Tuple[Color, Intensity])]=nothing,  #82 (line in Coconut source)
        styleBold: bool=False,  #83 (line in Coconut source)
        styleItalic: bool=False,  #84 (line in Coconut source)
        styleUnderlined: bool=False):  #85 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (styleColor, styleBold, styleItalic, styleUnderlined))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #81 (line in Coconut source)
        _field_defaults = {"styleColor": __new__.__defaults__[0], "styleBold": __new__.__defaults__[1], "styleItalic": __new__.__defaults__[2], "styleUnderlined": __new__.__defaults__[3]}  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('styleColor', 'styleBold', 'styleItalic', 'styleUnderlined'))  #81 (line in Coconut source)

colorNull = Style()  #95 (line in Coconut source)


def _color(intensity: Intensity, c: Color) -> Style:  #98 (line in Coconut source)
    return Style(Just((c, intensity)))  #98 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_color)  #98 (line in Coconut source)


def _bold(intensity: Intensity, c: Color) -> Style:  #99 (line in Coconut source)
    return Style(Just((c, intensity)), True)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bold)  #99 (line in Coconut source)


class ColorOptions(_coconut.NamedTuple("ColorOptions", [("colorQuote", 'Style'), ("colorString", 'Style'), ("colorError", 'Style'), ("colorNum", 'Style'), ("colorRainbowParens", '_coconut.typing.Sequence[Style]')])):  #102 (line in Coconut source)
    """
    data ColorOptions = ColorOptions
      { colorQuote :: Style, colorString :: Style, colorError :: Style, colorNum :: Style
      , colorRainbowParens :: [Style] }
    -- brackets take their colors from a list, by how deep they are
    """  #114 (line in Coconut source)


    #: defaultColorOptionsDarkBg :: ColorOptions
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('colorQuote', 'colorString', 'colorError', 'colorNum', 'colorRainbowParens')  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        colorQuote: Style  #102 (line in Coconut source)
        colorString: Style  #102 (line in Coconut source)
        colorError: Style  #102 (line in Coconut source)
        colorNum: Style  #102 (line in Coconut source)
        colorRainbowParens: _coconut.typing.Sequence[Style]  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (colorQuote, colorString, colorError, colorNum, colorRainbowParens,) = _coconut.data_field_getters(5)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('colorQuote', 'colorString', 'colorError', 'colorNum', 'colorRainbowParens'))  #102 (line in Coconut source)

defaultColorOptionsDarkBg = ColorOptions(  #118 (line in Coconut source)
    colorQuote=_bold(Vivid(), White()),  #119 (line in Coconut source)
    colorString=_bold(Vivid(), Blue()),  #120 (line in Coconut source)
    colorError=_bold(Vivid(), Red()),  #121 (line in Coconut source)
    colorNum=_bold(Vivid(), Green()),  #122 (line in Coconut source)
    colorRainbowParens=[  #123 (line in Coconut source)
        style(intensity, c)  #124 (line in Coconut source)
        for style, intensity in [  #125 (line in Coconut source)
            (_bold, Vivid()), (_color, Dull()), (_bold, Dull()), (_color, Vivid())]  #126 (line in Coconut source)
        for c in [Magenta(), Cyan(), Yellow()]])  #128 (line in Coconut source)

#: defaultColorOptionsLightBg :: ColorOptions
defaultColorOptionsLightBg = ColorOptions(  #133 (line in Coconut source)
    colorQuote=_bold(Vivid(), Black()),  #134 (line in Coconut source)
    colorString=_bold(Vivid(), Blue()),  #135 (line in Coconut source)
    colorError=_bold(Vivid(), Red()),  #136 (line in Coconut source)
    colorNum=_bold(Vivid(), Green()),  #137 (line in Coconut source)
    colorRainbowParens=[  #138 (line in Coconut source)
        style(intensity, c)  #139 (line in Coconut source)
        for style, intensity in [  #140 (line in Coconut source)
            (_bold, Vivid()), (_color, Dull()), (_bold, Dull()), (_color, Vivid())]  #141 (line in Coconut source)
        for c in [Magenta(), Cyan()]])  #143 (line in Coconut source)


def convertStyle(style: Style) -> AnsiStyle:  #148 (line in Coconut source)
    """
    convertStyle :: Style -> AnsiStyle
    """  #151 (line in Coconut source)
    if TYPE_CHECKING:  #152 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([([_shade(intensity)(c),]) for [c, intensity] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #154 (line in Coconut source)
    else:  #152 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #152 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #152 (line in Coconut source)
                _coconut_match_set_name_intensity = _coconut.unmatched  #152 (line in Coconut source)
                c = _coconut.unmatched  #154 (line in Coconut source)
                intensity = _coconut.unmatched  #154 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((c, intensity))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #152 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((c, intensity))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_0[0]  #152 (line in Coconut source)
            _coconut_match_set_name_intensity = _coconut_match_temp_0[1]  #152 (line in Coconut source)
            if _coconut_match_kwargs:  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((c, intensity))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            c = _coconut_match_set_name_c  #152 (line in Coconut source)
            intensity = _coconut_match_set_name_intensity  #152 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #152 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, intensity))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
            return [_shade(intensity)(c),]  #154 (line in Coconut source)

    return reduce(mappend, [  #152 (line in Coconut source)
        AnsiStyle.__mempty__(),  #153 (line in Coconut source)
        *maybe([], (((lambda _coconut_lambda_arg_0: ([([_shade(intensity)(c),]) for [c, intensity] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), style.styleColor),  #154 (line in Coconut source)
        *([bold,] if style.styleBold else []),  #155 (line in Coconut source)
        *([italicized,] if style.styleItalic else []),  #156 (line in Coconut source)
        *([underlined,] if style.styleUnderlined else [])])  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertStyle)  #148 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    def _shade(intensity: Intensity) -> (_coconut.typing.Callable[[Color], AnsiStyle]):  #161 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #161 (line in Coconut source)
            if _coconut.isinstance(intensity, Vivid) or _coconut.isinstance(intensity, Dull):  #161 (line in Coconut source)
                pass  #161 (line in Coconut source)
            else:  #161 (line in Coconut source)
                _coconut.match_must_be_total(intensity)  #161 (line in Coconut source)
        if _coconut.isinstance(intensity, Vivid):  #163 (line in Coconut source)
            return _ansi_color  #163 (line in Coconut source)
        if _coconut.isinstance(intensity, Dull):  #164 (line in Coconut source)
            return _ansi_dull  #164 (line in Coconut source)


        # Options:


        raise _coconut.NotImplementedError  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    @_coconut_match_params('1 intensity', {"intensity": 'Intensity', "return": '(_coconut.typing.Callable[[Color], AnsiStyle])'})  #161 (line in Coconut source)
    def _shade(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_0:  #163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Vivid):  #163 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Vivid and _coconut.len(_coconut_match_temp_1) == 0 else _coconut_match_data_fields(_coconut_match_temp_1, Vivid, 'Vivid', 0)  #163 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)

                return _ansi_color  #163 (line in Coconut source)

        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Dull):  #164 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Dull and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Dull, 'Dull', 0)  #164 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)

                return _ansi_dull  #164 (line in Coconut source)






        if _coconut_match_check_0 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shade', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




class _coconut_union_CheckColorTty(_coconut.union_base):  #170 (line in Coconut source)
    """
    data CheckColorTty = CheckColorTty | NoCheckColorTty
    -- whether there are only colors if the output is a terminal
    """  #174 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    if TYPE_CHECKING:  #170 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CheckColor], _coconut.typing.Type[NoCheckColor]], ...]]'  #170 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CheckColorTty]]'  #170 (line in Coconut source)
    else:  #170 (line in Coconut source)
        _coconut_union_variants = ('CheckColor', 'NoCheckColor')  #170 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CheckColorTty = _coconut.class_named(_coconut_py_str('CheckColorTty'))(_coconut_union_CheckColorTty)  #170 (line in Coconut source)
class CheckColor(_coconut_union_CheckColorTty, _coconut.collections.namedtuple("CheckColor", ()), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ()  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)

class NoCheckColor(_coconut_union_CheckColorTty, _coconut.collections.namedtuple("NoCheckColor", ()), _coconut.union_variant):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ()  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)



if TYPE_CHECKING:  #170 (line in Coconut source)
    CheckColorTty: _coconut.typing.TypeAlias = CheckColor | NoCheckColor  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    _coconut_union_CheckColorTty.__union_variants__ = (CheckColor, NoCheckColor)  #170 (line in Coconut source)
    _coconut_union_CheckColorTty.__union__ = _coconut_union_CheckColorTty  #170 (line in Coconut source)
    CheckColorTty = _coconut_union_CheckColorTty  #170 (line in Coconut source)

class _coconut_union_StringOutputStyle(_coconut.union_base):  #179 (line in Coconut source)
    """
    data StringOutputStyle = Literal | EscapeNonPrintable | DoNotEscapeNonPrintable
    -- strings as show writes them, or with their newlines and characters like é,
    --  and either with or without escapes for what can't be printed
    """  #184 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    if TYPE_CHECKING:  #179 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Literal], _coconut.typing.Type[EscapeNonPrintable], _coconut.typing.Type[DoNotEscapeNonPrintable]], ...]]'  #179 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StringOutputStyle]]'  #179 (line in Coconut source)
    else:  #179 (line in Coconut source)
        _coconut_union_variants = ('Literal', 'EscapeNonPrintable', 'DoNotEscapeNonPrintable')  #179 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_StringOutputStyle = _coconut.class_named(_coconut_py_str('StringOutputStyle'))(_coconut_union_StringOutputStyle)  #179 (line in Coconut source)
class Literal(_coconut_union_StringOutputStyle, _coconut.collections.namedtuple("Literal", ()), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ()  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)

class EscapeNonPrintable(_coconut_union_StringOutputStyle, _coconut.collections.namedtuple("EscapeNonPrintable", ()), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ()  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)

class DoNotEscapeNonPrintable(_coconut_union_StringOutputStyle, _coconut.collections.namedtuple("DoNotEscapeNonPrintable", ()), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ()  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)



if TYPE_CHECKING:  #179 (line in Coconut source)
    StringOutputStyle: _coconut.typing.TypeAlias = Literal | EscapeNonPrintable | DoNotEscapeNonPrintable  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    _coconut_union_StringOutputStyle.__union_variants__ = (Literal, EscapeNonPrintable, DoNotEscapeNonPrintable)  #179 (line in Coconut source)
    _coconut_union_StringOutputStyle.__union__ = _coconut_union_StringOutputStyle  #179 (line in Coconut source)
    StringOutputStyle = _coconut_union_StringOutputStyle  #179 (line in Coconut source)

class OutputOptions(_coconut.NamedTuple("OutputOptions", [("outputOptionsIndentAmount", 'int'), ("outputOptionsPageWidth", 'int'), ("outputOptionsCompact", 'bool'), ("outputOptionsCompactParens", 'bool'), ("outputOptionsInitialIndent", 'int'), ("outputOptionsColorOptions", 'Maybe[ColorOptions]'), ("outputOptionsStringStyle", 'StringOutputStyle')])):  #190 (line in Coconut source)
    """
    data OutputOptions = OutputOptions
      { outputOptionsIndentAmount :: Int, outputOptionsPageWidth :: Int, outputOptionsCompact :: Bool
      , outputOptionsCompactParens :: Bool, outputOptionsInitialIndent :: Int
      , outputOptionsColorOptions :: Maybe ColorOptions, outputOptionsStringStyle :: StringOutputStyle }
    -- compact output has whatever fits on a line (of the page's width) there,
    --  and compact parentheses close on the line of the last element
    """  #206 (line in Coconut source)


    #: defaultOutputOptionsNoColor :: OutputOptions
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('outputOptionsIndentAmount', 'outputOptionsPageWidth', 'outputOptionsCompact', 'outputOptionsCompactParens', 'outputOptionsInitialIndent', 'outputOptionsColorOptions', 'outputOptionsStringStyle')  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        outputOptionsIndentAmount: int  #190 (line in Coconut source)
        outputOptionsPageWidth: int  #190 (line in Coconut source)
        outputOptionsCompact: bool  #190 (line in Coconut source)
        outputOptionsCompactParens: bool  #190 (line in Coconut source)
        outputOptionsInitialIndent: int  #190 (line in Coconut source)
        outputOptionsColorOptions: Maybe[ColorOptions]  #190 (line in Coconut source)
        outputOptionsStringStyle: StringOutputStyle  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outputOptionsIndentAmount, outputOptionsPageWidth, outputOptionsCompact, outputOptionsCompactParens, outputOptionsInitialIndent, outputOptionsColorOptions, outputOptionsStringStyle,) = _coconut.data_field_getters(7)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)
    def __new__(cls,  #190 (line in Coconut source)
        outputOptionsIndentAmount: int=4,  #191 (line in Coconut source)
        outputOptionsPageWidth: int=80,  #192 (line in Coconut source)
        outputOptionsCompact: bool=False,  #193 (line in Coconut source)
        outputOptionsCompactParens: bool=False,  #194 (line in Coconut source)
        outputOptionsInitialIndent: int=0,  #195 (line in Coconut source)
        outputOptionsColorOptions: Maybe[ColorOptions]=nothing,  #196 (line in Coconut source)
        outputOptionsStringStyle: StringOutputStyle=EscapeNonPrintable()):  #197 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outputOptionsIndentAmount, outputOptionsPageWidth, outputOptionsCompact, outputOptionsCompactParens, outputOptionsInitialIndent, outputOptionsColorOptions, outputOptionsStringStyle))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #190 (line in Coconut source)
        _field_defaults = {"outputOptionsIndentAmount": __new__.__defaults__[0], "outputOptionsPageWidth": __new__.__defaults__[1], "outputOptionsCompact": __new__.__defaults__[2], "outputOptionsCompactParens": __new__.__defaults__[3], "outputOptionsInitialIndent": __new__.__defaults__[4], "outputOptionsColorOptions": __new__.__defaults__[5], "outputOptionsStringStyle": __new__.__defaults__[6]}  #190 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outputOptionsIndentAmount', 'outputOptionsPageWidth', 'outputOptionsCompact', 'outputOptionsCompactParens', 'outputOptionsInitialIndent', 'outputOptionsColorOptions', 'outputOptionsStringStyle'))  #190 (line in Coconut source)

defaultOutputOptionsNoColor = OutputOptions()  #210 (line in Coconut source)

#: defaultOutputOptionsDarkBg :: OutputOptions
defaultOutputOptionsDarkBg = OutputOptions(  #213 (line in Coconut source)
    outputOptionsColorOptions=Just(defaultColorOptionsDarkBg))  #214 (line in Coconut source)

#: defaultOutputOptionsLightBg :: OutputOptions
defaultOutputOptionsLightBg = OutputOptions(  #218 (line in Coconut source)
    outputOptionsColorOptions=Just(defaultColorOptionsLightBg))  #219 (line in Coconut source)


# Reading what show made:


class _coconut_union_Expr(_coconut.union_base):  #226 (line in Coconut source)
    """
    data Expr
      = Brackets (CommaSeparated [Expr]) | Braces (CommaSeparated [Expr]) | Parens (CommaSeparated [Expr])
      | StringLit String | CharLit String | NumberLit String | Other String
    -- text, by its quotes and brackets
    """  #232 (line in Coconut source)
    __slots__ = ()  #226 (line in Coconut source)
    if TYPE_CHECKING:  #226 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Brackets], _coconut.typing.Type[Braces], _coconut.typing.Type[Parens], _coconut.typing.Type[StringLit], _coconut.typing.Type[CharLit], _coconut.typing.Type[NumberLit], _coconut.typing.Type[Other]], ...]]'  #226 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Expr]]'  #226 (line in Coconut source)
    else:  #226 (line in Coconut source)
        _coconut_union_variants = ('Brackets', 'Braces', 'Parens', 'StringLit', 'CharLit', 'NumberLit', 'Other')  #226 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Expr = _coconut.class_named(_coconut_py_str('Expr'))(_coconut_union_Expr)  #226 (line in Coconut source)
class Brackets(_coconut_union_Expr, _coconut.NamedTuple("Brackets", [("elements", 'T.Any')]), _coconut.union_variant):  #233 (line in Coconut source)
    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('elements',)  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        elements: T.Any  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elements,) = _coconut.data_field_getters(1)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elements',))  #233 (line in Coconut source)
class Braces(_coconut_union_Expr, _coconut.NamedTuple("Braces", [("elements", 'T.Any')]), _coconut.union_variant):  #234 (line in Coconut source)
    __slots__ = ()  #234 (line in Coconut source)
    _coconut_is_data = True  #234 (line in Coconut source)
    __match_args__ = ('elements',)  #234 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #234 (line in Coconut source)
    def __eq__(self, other):  #234 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #234 (line in Coconut source)
    def __hash__(self):  #234 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        elements: T.Any  #234 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #234 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #234 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #234 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #234 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #234 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elements,) = _coconut.data_field_getters(1)  #234 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #234 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elements',))  #234 (line in Coconut source)
class Parens(_coconut_union_Expr, _coconut.NamedTuple("Parens", [("elements", 'T.Any')]), _coconut.union_variant):  #235 (line in Coconut source)
    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('elements',)  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        elements: T.Any  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elements,) = _coconut.data_field_getters(1)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elements',))  #235 (line in Coconut source)
class StringLit(_coconut_union_Expr, _coconut.NamedTuple("StringLit", [("text", 'str')]), _coconut.union_variant):  #236 (line in Coconut source)
    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ('text',)  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        text: str  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #236 (line in Coconut source)
class CharLit(_coconut_union_Expr, _coconut.NamedTuple("CharLit", [("text", 'str')]), _coconut.union_variant):  #237 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('text',)  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        text: str  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #237 (line in Coconut source)
class NumberLit(_coconut_union_Expr, _coconut.NamedTuple("NumberLit", [("text", 'str')]), _coconut.union_variant):  #238 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ('text',)  #238 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        text: str  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #238 (line in Coconut source)
class Other(_coconut_union_Expr, _coconut.NamedTuple("Other", [("text", 'str')]), _coconut.union_variant):  #239 (line in Coconut source)
    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ('text',)  #239 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        text: str  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #239 (line in Coconut source)


if TYPE_CHECKING:  #226 (line in Coconut source)
    Expr: _coconut.typing.TypeAlias = Brackets | Braces | Parens | StringLit | CharLit | NumberLit | Other  #226 (line in Coconut source)
else:  #226 (line in Coconut source)
    _coconut_union_Expr.__union_variants__ = (Brackets, Braces, Parens, StringLit, CharLit, NumberLit, Other)  #226 (line in Coconut source)
    _coconut_union_Expr.__union__ = _coconut_union_Expr  #226 (line in Coconut source)
    Expr = _coconut_union_Expr  #226 (line in Coconut source)

_TOKEN = _re.compile(r"""
    (?P<Open> [(\[{])
    | (?P<Close> [)\]}])
    | (?P<Comma> ,)
    | "(?P<String> (?:\\.|[^"\\]|\\\Z)*) (?:"|\Z)
    | '(?P<Char> (?:\\.|[^'\\]|\\\Z)*) (?:'|\Z)
    | (?P<Number> [0-9]+ (?:\.[0-9]*)?)
    | (?P<Other> (?: [^\W0-9][\w']* | [^\w{}\[\]()"',] )+ )
""", _re.VERBOSE | _re.DOTALL)  #250 (line in Coconut source)

_CLOSING = {"(": (")", Parens), "[": ("]", Brackets), "{": ("}", Braces)}  #252 (line in Coconut source)


class _Group(_coconut.NamedTuple("_Group", [("opening", 'str'), ("elements", 'T.Any'), ("exprs", 'T.Any')])):  #255 (line in Coconut source)
    """What's inside a bracket so far. Both are linked lists from the end, of elements and of the last one's parts."""  #256 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('opening', 'elements', 'exprs')  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        opening: str  #255 (line in Coconut source)
        elements: T.Any  #255 (line in Coconut source)
        exprs: T.Any  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opening, elements, exprs,) = _coconut.data_field_getters(3)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    def __new__(cls, opening: str, elements: T.Any=(), exprs: T.Any=()):  #255 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (opening, elements, exprs))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #255 (line in Coconut source)
        _field_defaults = {"elements": __new__.__defaults__[0], "exprs": __new__.__defaults__[1]}  #255 (line in Coconut source)

    @_coconut_tco  #257 (line in Coconut source)
    def add(self, expr: Expr) -> _Group:  #257 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(exprs=(expr, self.exprs))  #257 (line in Coconut source)


    def next_element(self) -> _Group:  #259 (line in Coconut source)
        return (_Group(self.opening, (_unlinked(self.exprs), self.elements))  #260 (line in Coconut source)
            if self.exprs  #261 (line in Coconut source)
            else self)  #262 (line in Coconut source)


    @_coconut_tco  #265 (line in Coconut source)
    def closed(self) -> Expr:  #265 (line in Coconut source)
        return _coconut_tail_call_of(_CLOSING[self.opening][1])(  #265 (line in Coconut source)
            _unlinked(self.next_element().elements))  #266 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opening', 'elements', 'exprs'))  #265 (line in Coconut source)

def _unlinked(xs: T.Any) -> T.List[T.Any]:  #270 (line in Coconut source)
    if TYPE_CHECKING:  #271 (line in Coconut source)
        _coconut_lambda_1 = (lambda rest: (rest or None))  #271 (line in Coconut source)
    else:  #271 (line in Coconut source)
        def _coconut_lambda_1(rest):  #271 (line in Coconut source)
            return rest or None  #271 (line in Coconut source)

    return list(unfold((((lambda rest: (rest or None)) if TYPE_CHECKING else _coconut_lambda_1)), xs))[::-1]  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #270 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def expressionParse(s: str) -> T.List[Expr]:  #274 (line in Coconut source)
    """
    expressionParse :: String -> [Expr]
    -- (it ends at a comma or a closing bracket that isn't inside of anything)
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(_parsed)(_TOKEN.finditer(s), _Group(""), ())  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expressionParse)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _parsed(tokens: T.Any, top: _Group, outer: T.Any) -> T.List[Expr]:  #282 (line in Coconut source)
    """outer is a linked list of the groups around top."""  #283 (line in Coconut source)
    def _coconut_mock_0(tokens, top, outer):  # type: (...) -> _coconut.typing.Any  #282 (line in Coconut source)
        return (tokens, top, outer,)  #282 (line in Coconut source)
    while True:  #282 (line in Coconut source)
        found = next(tokens, None)  #284 (line in Coconut source)
        if found is None:  #285 (line in Coconut source)
            return _coconut_tail_call_of(_unlinked)(_finished(top, outer).exprs)  #286 (line in Coconut source)
        text = found[found.lastgroup]  #287 (line in Coconut source)
        _coconut_case_match_to_0 = found.lastgroup  #288 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #289 (line in Coconut source)
        if TYPE_CHECKING:  #289 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #289 (line in Coconut source)
        if _coconut_case_match_to_0 == "Open":  #289 (line in Coconut source)
            _coconut_case_match_check_0 = True  #289 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #289 (line in Coconut source)
            try:  #290 (line in Coconut source)
                _coconut_tre_check_0 = _parsed is _coconut_recursive_func_0  #290 (line in Coconut source)
            except _coconut.NameError:  #290 (line in Coconut source)
                _coconut_tre_check_0 = False  #290 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #290 (line in Coconut source)
                (tokens, top, outer,) = (tokens, _Group(text), (top, outer),)  #290 (line in Coconut source)
                continue  #290 (line in Coconut source)
            else:  #290 (line in Coconut source)
                return _coconut_tail_call_of(_parsed)(tokens, _Group(text), (top, outer))  #290 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #291 (line in Coconut source)
            if _coconut_case_match_to_0 == "Close":  #291 (line in Coconut source)
                _coconut_case_match_check_0 = True  #291 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #291 (line in Coconut source)
                closed = _close(text, top, outer)  #292 (line in Coconut source)
                if closed is None:  #295 (line in Coconut source)
                    return _coconut_tail_call_of(_unlinked)(_finished(top, outer).exprs)  #294 (line in Coconut source)
                try:  #296 (line in Coconut source)
                    _coconut_tre_check_0 = _parsed is _coconut_recursive_func_0  #296 (line in Coconut source)
                except _coconut.NameError:  #296 (line in Coconut source)
                    _coconut_tre_check_0 = False  #296 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #296 (line in Coconut source)
                    (tokens, top, outer,) = _coconut_mock_0(tokens, *closed)  #296 (line in Coconut source)
                    continue  #296 (line in Coconut source)
                else:  #296 (line in Coconut source)
                    return _coconut_tail_call_of(_parsed)(tokens, *closed)  #296 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #298 (line in Coconut source)
            if _coconut_case_match_to_0 == "Comma":  #298 (line in Coconut source)
                _coconut_case_match_check_0 = True  #298 (line in Coconut source)
            if _coconut_case_match_check_0 and not (not outer):  #298 (line in Coconut source)
                _coconut_case_match_check_0 = False  #298 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #298 (line in Coconut source)
                if TYPE_CHECKING:  #298 (line in Coconut source)
                    assert not outer  #298 (line in Coconut source)
                return _coconut_tail_call_of(_unlinked)(top.exprs)  #299 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #300 (line in Coconut source)
            if TYPE_CHECKING:  #300 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #300 (line in Coconut source)
            if _coconut_case_match_to_0 == "Comma":  #300 (line in Coconut source)
                _coconut_case_match_check_0 = True  #300 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #300 (line in Coconut source)
                try:  #301 (line in Coconut source)
                    _coconut_tre_check_0 = _parsed is _coconut_recursive_func_0  #301 (line in Coconut source)
                except _coconut.NameError:  #301 (line in Coconut source)
                    _coconut_tre_check_0 = False  #301 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #301 (line in Coconut source)
                    (tokens, top, outer,) = (tokens, top.next_element(), outer,)  #301 (line in Coconut source)
                    continue  #301 (line in Coconut source)
                else:  #301 (line in Coconut source)
                    return _coconut_tail_call_of(_parsed)(tokens, top.next_element(), outer)  #301 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #302 (line in Coconut source)
            if _coconut_case_match_to_0 == "String":  #302 (line in Coconut source)
                _coconut_case_match_check_0 = True  #302 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #302 (line in Coconut source)
                try:  #303 (line in Coconut source)
                    _coconut_tre_check_0 = _parsed is _coconut_recursive_func_0  #303 (line in Coconut source)
                except _coconut.NameError:  #303 (line in Coconut source)
                    _coconut_tre_check_0 = False  #303 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #303 (line in Coconut source)
                    (tokens, top, outer,) = (tokens, top.add(StringLit(text)), outer,)  #303 (line in Coconut source)
                    continue  #303 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    return _coconut_tail_call_of(_parsed)(tokens, top.add(StringLit(text)), outer)  #303 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #304 (line in Coconut source)
            if TYPE_CHECKING:  #304 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #304 (line in Coconut source)
            if _coconut_case_match_to_0 == "Char":  #304 (line in Coconut source)
                _coconut_case_match_check_0 = True  #304 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #304 (line in Coconut source)
                try:  #305 (line in Coconut source)
                    _coconut_tre_check_0 = _parsed is _coconut_recursive_func_0  #305 (line in Coconut source)
                except _coconut.NameError:  #305 (line in Coconut source)
                    _coconut_tre_check_0 = False  #305 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #305 (line in Coconut source)
                    (tokens, top, outer,) = (tokens, top.add(CharLit(text)), outer,)  #305 (line in Coconut source)
                    continue  #305 (line in Coconut source)
                else:  #305 (line in Coconut source)
                    return _coconut_tail_call_of(_parsed)(tokens, top.add(CharLit(text)), outer)  #305 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #306 (line in Coconut source)
            if TYPE_CHECKING:  #306 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #306 (line in Coconut source)
            if _coconut_case_match_to_0 == "Number":  #306 (line in Coconut source)
                _coconut_case_match_check_0 = True  #306 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #306 (line in Coconut source)
                try:  #307 (line in Coconut source)
                    _coconut_tre_check_0 = _parsed is _coconut_recursive_func_0  #307 (line in Coconut source)
                except _coconut.NameError:  #307 (line in Coconut source)
                    _coconut_tre_check_0 = False  #307 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #307 (line in Coconut source)
                    (tokens, top, outer,) = (tokens, top.add(NumberLit(text)), outer,)  #307 (line in Coconut source)
                    continue  #307 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    return _coconut_tail_call_of(_parsed)(tokens, top.add(NumberLit(text)), outer)  #307 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #308 (line in Coconut source)
            try:  #309 (line in Coconut source)
                _coconut_tre_check_0 = _parsed is _coconut_recursive_func_0  #309 (line in Coconut source)
            except _coconut.NameError:  #309 (line in Coconut source)
                _coconut_tre_check_0 = False  #309 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #309 (line in Coconut source)
                (tokens, top, outer,) = (tokens, top.add(Other(text)), outer,)  #309 (line in Coconut source)
                continue  #309 (line in Coconut source)
            else:  #309 (line in Coconut source)
                return _coconut_tail_call_of(_parsed)(tokens, top.add(Other(text)), outer)  #309 (line in Coconut source)

        return None  #282 (line in Coconut source)

_coconut_recursive_func_0 = _parsed  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #282 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _close(text: str, top: _Group, outer: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_Group, T.Any])]:  #312 (line in Coconut source)
    """Ends the innermost group with this bracket, and those inside it, unless there isn't one."""  #313 (line in Coconut source)
    while True:  #312 (line in Coconut source)
        if not outer:  #314 (line in Coconut source)
            return None  #315 (line in Coconut source)
        parent, rest = outer  #316 (line in Coconut source)
        around = parent.add(top.closed())  #317 (line in Coconut source)
        if _CLOSING[top.opening][0] == text:  #320 (line in Coconut source)
            return (around, rest)  #320 (line in Coconut source)
        try:  #321 (line in Coconut source)
            _coconut_tre_check_0 = _close is _coconut_recursive_func_1  #321 (line in Coconut source)
        except _coconut.NameError:  #321 (line in Coconut source)
            _coconut_tre_check_0 = False  #321 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #321 (line in Coconut source)
            (text, top, outer,) = (text, around, rest,)  #321 (line in Coconut source)
            continue  #321 (line in Coconut source)
        else:  #321 (line in Coconut source)
            return _coconut_tail_call_of(_close)(text, around, rest)  #321 (line in Coconut source)
        return None  #312 (line in Coconut source)


_coconut_recursive_func_1 = _close  #312 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #312 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def _finished(top: _Group, outer: T.Any) -> _Group:  #325 (line in Coconut source)
    while True:  #325 (line in Coconut source)
        if outer:  #326 (line in Coconut source)
            try:  #326 (line in Coconut source)
                _coconut_tre_check_0 = _finished is _coconut_recursive_func_2  #326 (line in Coconut source)
            except _coconut.NameError:  #326 (line in Coconut source)
                _coconut_tre_check_0 = False  #326 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #326 (line in Coconut source)
                (top, outer,) = (outer[0].add(top.closed()), outer[1],)  #326 (line in Coconut source)
                continue  #326 (line in Coconut source)
            else:  #326 (line in Coconut source)
                return _coconut_tail_call_of(_finished)(outer[0].add(top.closed()), outer[1])  #326 (line in Coconut source)
        return top  #326 (line in Coconut source)
        return None  #325 (line in Coconut source)





_coconut_recursive_func_2 = _finished  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #325 (line in Coconut source)


# Laying it out:
class _coconut_union_Annotation(_coconut.union_base):  #332 (line in Coconut source)
    """
    data Annotation = Open | Close | Comma | Quote | String | Num
    """  #335 (line in Coconut source)
    __slots__ = ()  #332 (line in Coconut source)
    if TYPE_CHECKING:  #332 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Open], _coconut.typing.Type[Close], _coconut.typing.Type[Comma], _coconut.typing.Type[Quote], _coconut.typing.Type[String], _coconut.typing.Type[Num]], ...]]'  #332 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Annotation]]'  #332 (line in Coconut source)
    else:  #332 (line in Coconut source)
        _coconut_union_variants = ('Open', 'Close', 'Comma', 'Quote', 'String', 'Num')  #332 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Annotation = _coconut.class_named(_coconut_py_str('Annotation'))(_coconut_union_Annotation)  #332 (line in Coconut source)
class Open(_coconut_union_Annotation, _coconut.collections.namedtuple("Open", ()), _coconut.union_variant):  #336 (line in Coconut source)
    __slots__ = ()  #336 (line in Coconut source)
    _coconut_is_data = True  #336 (line in Coconut source)
    __match_args__ = ()  #336 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #336 (line in Coconut source)
    def __eq__(self, other):  #336 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #336 (line in Coconut source)
    def __hash__(self):  #336 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #336 (line in Coconut source)
    if not TYPE_CHECKING:  #336 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #336 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #336 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #336 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #336 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #336 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #336 (line in Coconut source)

class Close(_coconut_union_Annotation, _coconut.collections.namedtuple("Close", ()), _coconut.union_variant):  #337 (line in Coconut source)
    __slots__ = ()  #337 (line in Coconut source)
    _coconut_is_data = True  #337 (line in Coconut source)
    __match_args__ = ()  #337 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
    def __eq__(self, other):  #337 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #337 (line in Coconut source)
    def __hash__(self):  #337 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)

class Comma(_coconut_union_Annotation, _coconut.collections.namedtuple("Comma", ()), _coconut.union_variant):  #338 (line in Coconut source)
    __slots__ = ()  #338 (line in Coconut source)
    _coconut_is_data = True  #338 (line in Coconut source)
    __match_args__ = ()  #338 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #338 (line in Coconut source)
    def __eq__(self, other):  #338 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #338 (line in Coconut source)
    def __hash__(self):  #338 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #338 (line in Coconut source)
    if not TYPE_CHECKING:  #338 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #338 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #338 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #338 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #338 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #338 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #338 (line in Coconut source)

class Quote(_coconut_union_Annotation, _coconut.collections.namedtuple("Quote", ()), _coconut.union_variant):  #339 (line in Coconut source)
    __slots__ = ()  #339 (line in Coconut source)
    _coconut_is_data = True  #339 (line in Coconut source)
    __match_args__ = ()  #339 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #339 (line in Coconut source)
    def __eq__(self, other):  #339 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #339 (line in Coconut source)
    def __hash__(self):  #339 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #339 (line in Coconut source)
    if not TYPE_CHECKING:  #339 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #339 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #339 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #339 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #339 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #339 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #339 (line in Coconut source)

class String(_coconut_union_Annotation, _coconut.collections.namedtuple("String", ()), _coconut.union_variant):  #340 (line in Coconut source)
    __slots__ = ()  #340 (line in Coconut source)
    _coconut_is_data = True  #340 (line in Coconut source)
    __match_args__ = ()  #340 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #340 (line in Coconut source)
    def __eq__(self, other):  #340 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #340 (line in Coconut source)
    def __hash__(self):  #340 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #340 (line in Coconut source)
    if not TYPE_CHECKING:  #340 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #340 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #340 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #340 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #340 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #340 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #340 (line in Coconut source)

class Num(_coconut_union_Annotation, _coconut.collections.namedtuple("Num", ()), _coconut.union_variant):  #341 (line in Coconut source)
    __slots__ = ()  #341 (line in Coconut source)
    _coconut_is_data = True  #341 (line in Coconut source)
    __match_args__ = ()  #341 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #341 (line in Coconut source)
    def __eq__(self, other):  #341 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #341 (line in Coconut source)
    def __hash__(self):  #341 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #341 (line in Coconut source)
    if not TYPE_CHECKING:  #341 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #341 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #341 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #341 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #341 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #341 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #341 (line in Coconut source)



if TYPE_CHECKING:  #332 (line in Coconut source)
    Annotation: _coconut.typing.TypeAlias = Open | Close | Comma | Quote | String | Num  #332 (line in Coconut source)
else:  #332 (line in Coconut source)
    _coconut_union_Annotation.__union_variants__ = (Open, Close, Comma, Quote, String, Num)  #332 (line in Coconut source)
    _coconut_union_Annotation.__union__ = _coconut_union_Annotation  #332 (line in Coconut source)
    Annotation = _coconut_union_Annotation  #332 (line in Coconut source)

@_coconut_tco  #344 (line in Coconut source)
def prettyExprs_(opts: OutputOptions, exprs: _coconut.typing.Sequence[Expr]) -> Doc:  #344 (line in Coconut source)
    """
    prettyExprs' :: OutputOptions -> [Expr] -> Doc Annotation
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(hcat)([prettyExpr(opts, x) for x in exprs[:1]] + [prettyExprs(opts, exprs[1:]),])  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyExprs_)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def prettyExprs(opts: OutputOptions, exprs: _coconut.typing.Sequence[Expr]) -> Doc:  #351 (line in Coconut source)
    """
    prettyExprs :: OutputOptions -> [Expr] -> Doc Annotation
    -- those with several elements go on lines of their own
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(hcat)([(  #356 (line in Coconut source)
            nest(2, prettyExpr(opts, x))  #358 (line in Coconut source)
            if isSimple(x)  #359 (line in Coconut source)
            else nest(  #360 (line in Coconut source)
                opts.outputOptionsIndentAmount, (mappend)(line_, prettyExpr(opts, x))))  #361 (line in Coconut source)
        for x in exprs])  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyExprs)  #351 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def prettyExpr(opts: OutputOptions, expr: Expr) -> Doc:  #368 (line in Coconut source)
    """
    prettyExpr :: OutputOptions -> Expr -> Doc Annotation
    """  #371 (line in Coconut source)
    _coconut_where_doc_0 = _pretty(opts, expr)  #373 (line in Coconut source)


    if opts.outputOptionsCompact:  #372 (line in Coconut source)
        return _coconut_tail_call_of(group)(_coconut_where_doc_0)  #372 (line in Coconut source)
    return _coconut_where_doc_0  #372 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyExpr)  #368 (line in Coconut source)


if TYPE_CHECKING:  #376 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    def _pretty(opts: OutputOptions, expr: Expr) -> Doc:  #376 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #376 (line in Coconut source)
            if _coconut.isinstance(expr, Brackets) or _coconut.isinstance(expr, Braces) or _coconut.isinstance(expr, Parens) or _coconut.isinstance(expr, StringLit) or _coconut.isinstance(expr, CharLit) or _coconut.isinstance(expr, NumberLit) or _coconut.isinstance(expr, Other):  #376 (line in Coconut source)
                pass  #376 (line in Coconut source)
            else:  #376 (line in Coconut source)
                _coconut.match_must_be_total(expr)  #376 (line in Coconut source)
        if _coconut.isinstance(expr, Brackets):  #378 (line in Coconut source)
            _coconut_case_xss_0 = expr.elements  #378 (line in Coconut source)
            return _elements(opts, "[", "]", _coconut_case_xss_0)  #378 (line in Coconut source)
        if _coconut.isinstance(expr, Braces):  #379 (line in Coconut source)
            _coconut_case_xss_1 = expr.elements  #379 (line in Coconut source)
            return _elements(opts, "{", "}", _coconut_case_xss_1)  #379 (line in Coconut source)
        if _coconut.isinstance(expr, Parens):  #380 (line in Coconut source)
            _coconut_case_xss_2 = expr.elements  #380 (line in Coconut source)
            return _elements(opts, "(", ")", _coconut_case_xss_2)  #380 (line in Coconut source)
        if _coconut.isinstance(expr, StringLit):  #381 (line in Coconut source)
            _coconut_case_s_0 = expr.text  #381 (line in Coconut source)
            return _quoted('"', _string(opts.outputOptionsStringStyle, _coconut_case_s_0))  #381 (line in Coconut source)
        if _coconut.isinstance(expr, CharLit):  #382 (line in Coconut source)
            _coconut_case_s_1 = expr.text  #382 (line in Coconut source)
            return _quoted("'", _string(opts.outputOptionsStringStyle, _coconut_case_s_1))  #382 (line in Coconut source)
        if _coconut.isinstance(expr, NumberLit):  #383 (line in Coconut source)
            _coconut_case_s_2 = expr.text  #383 (line in Coconut source)
            return annotate(Num(), pretty(_coconut_case_s_2))  #383 (line in Coconut source)
        if _coconut.isinstance(expr, Other):  #384 (line in Coconut source)
            _coconut_case_s_3 = expr.text  #384 (line in Coconut source)
            return pretty(_coconut_case_s_3)  #384 (line in Coconut source)


        raise _coconut.NotImplementedError  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    @_coconut_match_params('2 opts, expr', {"opts": 'OutputOptions', "expr": 'Expr', "return": 'Doc'})  #376 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #376 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #376 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #376 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #376 (line in Coconut source)
        if not _coconut_match_check_1:  #378 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opts" not in _coconut_match_kwargs):  #378 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #378 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #378 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Brackets):  #378 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Brackets and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Brackets, 'Brackets', 1)  #378 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #378 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_6[0]  #378 (line in Coconut source)
                        if not _coconut_match_kwargs:  #378 (line in Coconut source)
                            _coconut_match_check_1 = True  #378 (line in Coconut source)
            if _coconut_match_check_1:  #378 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #378 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #378 (line in Coconut source)

                return _coconut_tail_call_of(_elements)(opts, "[", "]", xss)  #378 (line in Coconut source)

        if not _coconut_match_check_1:  #379 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opts" not in _coconut_match_kwargs):  #379 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #379 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #379 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Braces):  #379 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Braces and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Braces, 'Braces', 1)  #379 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #379 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_8[0]  #379 (line in Coconut source)
                        if not _coconut_match_kwargs:  #379 (line in Coconut source)
                            _coconut_match_check_1 = True  #379 (line in Coconut source)
            if _coconut_match_check_1:  #379 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #379 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #379 (line in Coconut source)

                return _coconut_tail_call_of(_elements)(opts, "{", "}", xss)  #379 (line in Coconut source)

        if not _coconut_match_check_1:  #380 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opts" not in _coconut_match_kwargs):  #380 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #380 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Parens):  #380 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Parens and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Parens, 'Parens', 1)  #380 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #380 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_10[0]  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_1 = True  #380 (line in Coconut source)
            if _coconut_match_check_1:  #380 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #380 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #380 (line in Coconut source)

                return _coconut_tail_call_of(_elements)(opts, "(", ")", xss)  #380 (line in Coconut source)

        if not _coconut_match_check_1:  #381 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opts" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #381 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, StringLit):  #381 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is StringLit and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, StringLit, 'StringLit', 1)  #381 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #381 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_12[0]  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_1 = True  #381 (line in Coconut source)
            if _coconut_match_check_1:  #381 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #381 (line in Coconut source)
                s = _coconut_match_set_name_s  #381 (line in Coconut source)

                return _coconut_tail_call_of(_quoted)('"', _string(opts.outputOptionsStringStyle, s))  #381 (line in Coconut source)

        if not _coconut_match_check_1:  #382 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opts" not in _coconut_match_kwargs):  #382 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #382 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, CharLit):  #382 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is CharLit and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, CharLit, 'CharLit', 1)  #382 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_14[0]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_1 = True  #382 (line in Coconut source)
            if _coconut_match_check_1:  #382 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #382 (line in Coconut source)
                s = _coconut_match_set_name_s  #382 (line in Coconut source)

                return _coconut_tail_call_of(_quoted)("'", _string(opts.outputOptionsStringStyle, s))  #382 (line in Coconut source)

        if not _coconut_match_check_1:  #383 (line in Coconut source)
            if _coconut_match_args_len == 2:  #383 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, NumberLit):  #383 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is NumberLit and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, NumberLit, 'NumberLit', 1)  #383 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #383 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_16[0]  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_1 = True  #383 (line in Coconut source)
            if _coconut_match_check_1:  #383 (line in Coconut source)
                s = _coconut_match_set_name_s  #383 (line in Coconut source)

                return _coconut_tail_call_of(annotate)(Num(), pretty(s))  #383 (line in Coconut source)

        if not _coconut_match_check_1:  #384 (line in Coconut source)
            if _coconut_match_args_len == 2:  #384 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Other):  #384 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Other and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Other, 'Other', 1)  #384 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #384 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_18[0]  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_1 = True  #384 (line in Coconut source)
            if _coconut_match_check_1:  #384 (line in Coconut source)
                s = _coconut_match_set_name_s  #384 (line in Coconut source)

                return _coconut_tail_call_of(pretty)(s)  #384 (line in Coconut source)



        if _coconut_match_check_1 is False:  #376 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty', _coconut_match_args, _coconut_match_kwargs)  #376 (line in Coconut source)




@_coconut_tco  #387 (line in Coconut source)
def _quoted(mark: str, s: str) -> Doc:  #387 (line in Coconut source)
    _coconut_where_quote_0 = annotate(Quote(), mark)  #389 (line in Coconut source)


    return _coconut_tail_call_of(enclose)(_coconut_where_quote_0, _coconut_where_quote_0, annotate(String(), pretty(s)))  #388 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #387 (line in Coconut source)


if TYPE_CHECKING:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    def _string(style: StringOutputStyle, s: str) -> str:  #392 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #392 (line in Coconut source)
            if _coconut.isinstance(style, Literal) or _coconut.isinstance(style, EscapeNonPrintable) or _coconut.isinstance(style, DoNotEscapeNonPrintable):  #392 (line in Coconut source)
                pass  #392 (line in Coconut source)
            else:  #392 (line in Coconut source)
                _coconut.match_must_be_total(style)  #392 (line in Coconut source)
        if _coconut.isinstance(style, Literal):  #394 (line in Coconut source)
            return s  #394 (line in Coconut source)
        if _coconut.isinstance(style, EscapeNonPrintable):  #395 (line in Coconut source)
            return "".join(map(_escaped, _read(s)))  #395 (line in Coconut source)
        if _coconut.isinstance(style, DoNotEscapeNonPrintable):  #396 (line in Coconut source)
            return _read(s)  #396 (line in Coconut source)


        raise _coconut.NotImplementedError  #392 (line in Coconut source)
else:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    @_coconut_match_params('1 style, s', {"style": 'StringOutputStyle', "s": 'str', "return": 'str'})  #392 (line in Coconut source)
    def _string(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #392 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #392 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #392 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #392 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #392 (line in Coconut source)
        if not _coconut_match_check_2:  #394 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #394 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #394 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Literal):  #394 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Literal and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, Literal, 'Literal', 0)  #394 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_20  #394 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_2 = True  #394 (line in Coconut source)
            if _coconut_match_check_2:  #394 (line in Coconut source)
                s = _coconut_match_set_name_s  #394 (line in Coconut source)

                return s  #394 (line in Coconut source)

        if not _coconut_match_check_2:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #395 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #395 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #395 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, EscapeNonPrintable):  #395 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is EscapeNonPrintable and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, EscapeNonPrintable, 'EscapeNonPrintable', 0)  #395 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #395 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_2 = True  #395 (line in Coconut source)
            if _coconut_match_check_2:  #395 (line in Coconut source)
                s = _coconut_match_set_name_s  #395 (line in Coconut source)

                return "".join(map(_escaped, _read(s)))  #395 (line in Coconut source)

        if not _coconut_match_check_2:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #396 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #396 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, DoNotEscapeNonPrintable):  #396 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is DoNotEscapeNonPrintable and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, DoNotEscapeNonPrintable, 'DoNotEscapeNonPrintable', 0)  #396 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_26  #396 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_2 = True  #396 (line in Coconut source)
            if _coconut_match_check_2:  #396 (line in Coconut source)
                s = _coconut_match_set_name_s  #396 (line in Coconut source)

                return _coconut_tail_call_of(_read)(s)  #396 (line in Coconut source)



        if _coconut_match_check_2 is False:  #392 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _string', _coconut_match_args, _coconut_match_kwargs)  #392 (line in Coconut source)




@_coconut_tco  #399 (line in Coconut source)
def _read(s: str) -> str:  #399 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(s, ident, readMaybe('"' + s + '"', str))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #399 (line in Coconut source)


def _escaped(c: str) -> str:  #402 (line in Coconut source)
    return c if c.isprintable() or c == "\n" else f"\\x{ord(c):x}"  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #402 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def _elements(opts: OutputOptions, opening: str, closing: str, xss: T.Any) -> Doc:  #405 (line in Coconut source)
    _coconut_case_match_to_1 = xss  #406 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #407 (line in Coconut source)
    if not TYPE_CHECKING:  #407 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #407 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #407 (line in Coconut source)
        if TYPE_CHECKING:  #407 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #407 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #407 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #407 (line in Coconut source)
            _coconut_case_match_check_1 = True  #407 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #407 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #407 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #407 (line in Coconut source)
        inside = pretty("")  #407 (line in Coconut source)
    else:  #408 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #408 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #408 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #408 (line in Coconut source)
                xs = _coconut.unmatched  #408 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #408 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_case_match_to_1[0]  #408 (line in Coconut source)
                _coconut_case_match_check_1 = True  #408 (line in Coconut source)
            if _coconut_case_match_check_1:  #408 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #408 (line in Coconut source)
            if _coconut_case_match_check_1 and not (all(map(isSimple, xs))):  #408 (line in Coconut source)
                _coconut_case_match_check_1 = False  #408 (line in Coconut source)

            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #408 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [xs]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #408 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                assert all(map(isSimple, xs))  #408 (line in Coconut source)
            inside = ((mappend)((mappend)(space, hcat([prettyExpr(opts, x) for x in xs])), space))  #409 (line in Coconut source)
        else:  #414 (line in Coconut source)
            inside = (mappend)(  #414 (line in Coconut source)
                concatWith(  #411 (line in Coconut source)
                _coconut_partial(_with_comma, opts.outputOptionsCompact),  #412 (line in Coconut source)
                [(mappend)(_space_before(xs), prettyExprs(opts, xs)) for xs in xss]),  #413 (line in Coconut source)
                (space if opts.outputOptionsCompactParens else line))  #414 (line in Coconut source)
    return _coconut_tail_call_of(enclose)(annotate(Open(), opening), annotate(Close(), closing), inside)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #405 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def _with_comma(compact: bool, a: Doc, b: Doc) -> Doc:  #418 (line in Coconut source)
    return _coconut_tail_call_of((mappend))((mappend)((a if compact else (mappend)(a, line_)), annotate(Comma(), ",")), b)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_comma)  #418 (line in Coconut source)


if TYPE_CHECKING:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    def _space_before(xs: T.Any) -> Doc:  #422 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #424 (line in Coconut source)
        _coconut_case_item_0 = xs  #424 (line in Coconut source)
        if _coconut.bool():  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #424 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #424 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Other)  #424 (line in Coconut source)
            s = _coconut_case_item_1.text  #424 (line in Coconut source)
            if s.startswith(" "):  #424 (line in Coconut source)
                return pretty("")  #424 (line in Coconut source)
        return space  #425 (line in Coconut source)


else:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.Any', "return": 'Doc'})  #422 (line in Coconut source)
    def _space_before(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #422 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #422 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
        if not _coconut_match_check_3:  #424 (line in Coconut source)
            if _coconut_match_args_len == 1:  #424 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #424 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) >= 1):  #424 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28[0]  #424 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, Other):  #424 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Other and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, Other, 'Other', 1)  #424 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #424 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_30[0]  #424 (line in Coconut source)
                            if not _coconut_match_kwargs:  #424 (line in Coconut source)
                                _coconut_match_check_3 = True  #424 (line in Coconut source)
            if _coconut_match_check_3:  #424 (line in Coconut source)
                s = _coconut_match_set_name_s  #424 (line in Coconut source)
                if s.startswith(" "):  #424 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #424 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Other(s)] + _ if s.startswith(" "))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #424 (line in Coconut source)

                    return _coconut_tail_call_of(pretty)("")  #424 (line in Coconut source)
                else:  #424 (line in Coconut source)
                    _coconut_match_check_3 = False  #424 (line in Coconut source)

        if not _coconut_match_check_3:  #425 (line in Coconut source)
            if _coconut_match_args_len == 1:  #425 (line in Coconut source)
                if not _coconut_match_kwargs:  #425 (line in Coconut source)
                    _coconut_match_check_3 = True  #425 (line in Coconut source)
            if _coconut_match_check_3:  #425 (line in Coconut source)

                return space  #425 (line in Coconut source)



        if _coconut_match_check_3 is False:  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _space_before', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)




if TYPE_CHECKING:  #428 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    def isSimple(expr: Expr) -> bool:  #428 (line in Coconut source)
        """
    isSimple :: Expr -> Bool
    -- whether it goes on the line of what's before it
    """  #428 (line in Coconut source)

        if _coconut.isinstance(expr, Brackets):  #434 (line in Coconut source)
            _coconut_case_xss_3 = expr.elements  #434 (line in Coconut source)
            return _is_list_simple(_coconut_case_xss_3)  #434 (line in Coconut source)
        if _coconut.isinstance(expr, Braces):  #435 (line in Coconut source)
            _coconut_case_xss_4 = expr.elements  #435 (line in Coconut source)
            return _is_list_simple(_coconut_case_xss_4)  #435 (line in Coconut source)
        if _coconut.isinstance(expr, Parens):  #436 (line in Coconut source)
            _coconut_case_xss_5 = expr.elements  #436 (line in Coconut source)
            return _is_list_simple(_coconut_case_xss_5)  #436 (line in Coconut source)
        return True  #437 (line in Coconut source)


else:  #428 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    @_coconut_match_params('1 expr', {"expr": 'Expr', "return": 'bool'})  #428 (line in Coconut source)
    def isSimple(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #428 (line in Coconut source)
        """
    isSimple :: Expr -> Bool
    -- whether it goes on the line of what's before it
    """  #428 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #428 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #428 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #428 (line in Coconut source)
        if not _coconut_match_check_4:  #434 (line in Coconut source)
            if _coconut_match_args_len == 1:  #434 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #434 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Brackets):  #434 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Brackets and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, Brackets, 'Brackets', 1)  #434 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #434 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_32[0]  #434 (line in Coconut source)
                        if not _coconut_match_kwargs:  #434 (line in Coconut source)
                            _coconut_match_check_4 = True  #434 (line in Coconut source)
            if _coconut_match_check_4:  #434 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #434 (line in Coconut source)

                return _coconut_tail_call_of(_is_list_simple)(xss)  #434 (line in Coconut source)

        if not _coconut_match_check_4:  #435 (line in Coconut source)
            if _coconut_match_args_len == 1:  #435 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Braces):  #435 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Braces and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, Braces, 'Braces', 1)  #435 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #435 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_34[0]  #435 (line in Coconut source)
                        if not _coconut_match_kwargs:  #435 (line in Coconut source)
                            _coconut_match_check_4 = True  #435 (line in Coconut source)
            if _coconut_match_check_4:  #435 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #435 (line in Coconut source)

                return _coconut_tail_call_of(_is_list_simple)(xss)  #435 (line in Coconut source)

        if not _coconut_match_check_4:  #436 (line in Coconut source)
            if _coconut_match_args_len == 1:  #436 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #436 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Parens):  #436 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Parens and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, Parens, 'Parens', 1)  #436 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #436 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_36[0]  #436 (line in Coconut source)
                        if not _coconut_match_kwargs:  #436 (line in Coconut source)
                            _coconut_match_check_4 = True  #436 (line in Coconut source)
            if _coconut_match_check_4:  #436 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #436 (line in Coconut source)

                return _coconut_tail_call_of(_is_list_simple)(xss)  #436 (line in Coconut source)

        if not _coconut_match_check_4:  #437 (line in Coconut source)
            if _coconut_match_args_len == 1:  #437 (line in Coconut source)
                if not _coconut_match_kwargs:  #437 (line in Coconut source)
                    _coconut_match_check_4 = True  #437 (line in Coconut source)
            if _coconut_match_check_4:  #437 (line in Coconut source)

                return True  #437 (line in Coconut source)



        if _coconut_match_check_4 is False:  #428 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isSimple', _coconut_match_args, _coconut_match_kwargs)  #428 (line in Coconut source)




@_coconut_tco  #440 (line in Coconut source)
def _is_list_simple(xss: T.Any) -> bool:  #440 (line in Coconut source)
    _coconut_case_match_to_2 = xss  #441 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #442 (line in Coconut source)
    if not TYPE_CHECKING:  #442 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #442 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #442 (line in Coconut source)
        if TYPE_CHECKING:  #442 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #442 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #442 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 0):  #442 (line in Coconut source)
            _coconut_case_match_check_2 = True  #442 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #442 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #442 (line in Coconut source)
        return True  #442 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #443 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #443 (line in Coconut source)
            if TYPE_CHECKING:  #443 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #443 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #443 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #443 (line in Coconut source)
                x = _coconut.unmatched  #443 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 1):  #443 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_case_match_to_2[0]  #443 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 1):  #443 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37[0]  #443 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #443 (line in Coconut source)
            if _coconut_case_match_check_2:  #443 (line in Coconut source)
                x = _coconut_match_set_name_x  #443 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #443 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [[x]]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #443 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #443 (line in Coconut source)
            return _coconut_tail_call_of(isSimple)(x)  #443 (line in Coconut source)
    return False  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list_simple)  #440 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def layoutStringAbstract(opts: OutputOptions, s: str) -> SimpleDocStream:  #447 (line in Coconut source)
    """
    layoutStringAbstract :: OutputOptions -> String -> SimpleDocStream Annotation
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of((removeTrailingWhitespace))(  #451 (line in Coconut source)
        (layoutSmart)(  #453 (line in Coconut source)
        LayoutOptions(AvailablePerLine(opts.outputOptionsPageWidth, 1)),  #454 (line in Coconut source)
        (indent)(  #451 (line in Coconut source)
        opts.outputOptionsInitialIndent,  #452 (line in Coconut source)
        (prettyExprs_)(opts, expressionParse(s)))))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutStringAbstract)  #447 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def layoutString(opts: OutputOptions, s: str) -> SimpleDocStream:  #458 (line in Coconut source)
    """
    layoutString :: OutputOptions -> String -> SimpleDocStream Style
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of((maybe(  #462 (line in Coconut source)
        unAnnotateS, lambda colors: _coconut_partial(annotateStyle, colors), opts.outputOptionsColorOptions)))(  #463 (line in Coconut source)
        layoutStringAbstract(opts, s))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutString)  #458 (line in Coconut source)


def annotateStyle(colors: ColorOptions, stream: SimpleDocStream) -> SimpleDocStream:  #467 (line in Coconut source)
    """
    annotateStyle :: OutputOptions -> SimpleDocStream Annotation -> SimpleDocStream Style
    """  #470 (line in Coconut source)
    initial: T.Any = (0, None)  #471 (line in Coconut source)
    if TYPE_CHECKING:  #472 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, elem: ([(_styled(colors, depth, elem)) for [depth, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #473 (line in Coconut source)
    else:  #472 (line in Coconut source)
        @_coconut_tco  #472 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, elem')  #472 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)
            if TYPE_CHECKING:  #472 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut.unmatched  #472 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut.unmatched  #472 (line in Coconut source)
                depth = _coconut.unmatched  #473 (line in Coconut source)
                elem = _coconut.unmatched  #473 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #473 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("elem" in _coconut_match_kwargs))):  #472 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((depth, _), elem)', _coconut_match_args, _coconut_match_kwargs)  #472 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_match_args[0]  #472 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("elem")  #472 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2)):  #472 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((depth, _), elem)', _coconut_match_args, _coconut_match_kwargs)  #472 (line in Coconut source)
            _coconut_match_set_name_depth = _coconut_match_temp_38[0]  #472 (line in Coconut source)
            _coconut_match_set_name_elem = _coconut_match_temp_39  #472 (line in Coconut source)
            if _coconut_match_kwargs:  #472 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((depth, _), elem)', _coconut_match_args, _coconut_match_kwargs)  #472 (line in Coconut source)
            depth = _coconut_match_set_name_depth  #472 (line in Coconut source)
            elem = _coconut_match_set_name_elem  #472 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #472 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((depth, _), elem)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #472 (line in Coconut source)
            return _coconut_tail_call_of(_styled)(colors, depth, elem)  #473 (line in Coconut source)

    states = scan(  #472 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, elem: ([(_styled(colors, depth, elem)) for [depth, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), stream, initial)  #473 (line in Coconut source)
    return tuple((elem for _, elem in states))[1:]  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotateStyle)  #467 (line in Coconut source)


def _styled(colors: ColorOptions, depth: int, elem: SimpleDoc) -> (_coconut.typing.Tuple[int, SimpleDoc]):  #478 (line in Coconut source)
    """An element with its style, and how deep in brackets the next one is."""  #479 (line in Coconut source)
    _coconut_case_match_to_3 = elem  #480 (line in Coconut source)
    if not TYPE_CHECKING:  #481 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_sentinel  #481 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #481 (line in Coconut source)
    if not TYPE_CHECKING:  #481 (line in Coconut source)
        _coconut_case_fact_2 = _coconut.isinstance(_coconut_case_match_to_3, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush))  #481 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_2:  #481 (line in Coconut source)
        if TYPE_CHECKING:  #481 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #481 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush))):  #481 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_3, SAnnPush, 'SAnnPush', 1)  # type: _coconut_matched_fields  #481 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #481 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_temp_40[0]  #481 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Open):  #481 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Open and _coconut.len(_coconut_match_temp_41) == 0 else _coconut_match_data_fields(_coconut_match_temp_41, Open, 'Open', 0)  #481 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #481 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #481 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #481 (line in Coconut source)
        return (depth + 1, SAnnPush(_rainbow(colors, depth + 1)))  #481 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #482 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #482 (line in Coconut source)
            if TYPE_CHECKING:  #482 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #482 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush))):  #482 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_3, SAnnPush, 'SAnnPush', 1) if TYPE_CHECKING or _coconut_match_temp_40 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #482 (line in Coconut source)
                if _coconut_match_temp_43 is not None:  #482 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43[0]  #482 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, Close):  #482 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Close and _coconut.len(_coconut_match_temp_44) == 0 else _coconut_match_data_fields(_coconut_match_temp_44, Close, 'Close', 0)  #482 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #482 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #482 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #482 (line in Coconut source)
            return (depth - 1, SAnnPush(_rainbow(colors, depth)))  #482 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #483 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #483 (line in Coconut source)
            if TYPE_CHECKING:  #483 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #483 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush))):  #483 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_3, SAnnPush, 'SAnnPush', 1) if TYPE_CHECKING or _coconut_match_temp_40 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #483 (line in Coconut source)
                if _coconut_match_temp_46 is not None:  #483 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46[0]  #483 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Comma):  #483 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Comma and _coconut.len(_coconut_match_temp_47) == 0 else _coconut_match_data_fields(_coconut_match_temp_47, Comma, 'Comma', 0)  #483 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #483 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #483 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #483 (line in Coconut source)
            return (depth, SAnnPush(_rainbow(colors, depth)))  #483 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #484 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #484 (line in Coconut source)
            if TYPE_CHECKING:  #484 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #484 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush))):  #484 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_3, SAnnPush, 'SAnnPush', 1) if TYPE_CHECKING or _coconut_match_temp_40 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #484 (line in Coconut source)
                if _coconut_match_temp_49 is not None:  #484 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49[0]  #484 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, Quote):  #484 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Quote and _coconut.len(_coconut_match_temp_50) == 0 else _coconut_match_data_fields(_coconut_match_temp_50, Quote, 'Quote', 0)  #484 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #484 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #484 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #484 (line in Coconut source)
            return (depth, SAnnPush(colors.colorQuote))  #484 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #485 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #485 (line in Coconut source)
            if TYPE_CHECKING:  #485 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #485 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush))):  #485 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_3, SAnnPush, 'SAnnPush', 1) if TYPE_CHECKING or _coconut_match_temp_40 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #485 (line in Coconut source)
                if _coconut_match_temp_52 is not None:  #485 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52[0]  #485 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, String):  #485 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is String and _coconut.len(_coconut_match_temp_53) == 0 else _coconut_match_data_fields(_coconut_match_temp_53, String, 'String', 0)  #485 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #485 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #485 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #485 (line in Coconut source)
            return (depth, SAnnPush(colors.colorString))  #485 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #486 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #486 (line in Coconut source)
            if TYPE_CHECKING:  #486 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #486 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush))):  #486 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_3, SAnnPush, 'SAnnPush', 1) if TYPE_CHECKING or _coconut_match_temp_40 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #486 (line in Coconut source)
                if _coconut_match_temp_55 is not None:  #486 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55[0]  #486 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, Num):  #486 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is Num and _coconut.len(_coconut_match_temp_56) == 0 else _coconut_match_data_fields(_coconut_match_temp_56, Num, 'Num', 0)  #486 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #486 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #486 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #486 (line in Coconut source)
            return (depth, SAnnPush(colors.colorNum))  #486 (line in Coconut source)
    return (depth, elem)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styled)  #478 (line in Coconut source)


def _rainbow(colors: ColorOptions, depth: int) -> Style:  #490 (line in Coconut source)
    styles = colors.colorRainbowParens or [colorNull,]  #491 (line in Coconut source)
    return styles[(depth - 1) % len(styles)] if depth > 0 else colors.colorError  #492 (line in Coconut source)


# With options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rainbow)  #490 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def pStringOpt(opts: OutputOptions, s: str) -> str:  #498 (line in Coconut source)
    """
    pStringOpt :: OutputOptions -> String -> Text
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(renderStrict)(reAnnotateS(convertStyle, layoutString(opts, s)))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pStringOpt)  #498 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def pShowOpt(opts: OutputOptions, x: T.Any) -> str:  #505 (line in Coconut source)
    """
    pShowOpt :: Show a => OutputOptions -> a -> Text
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(pStringOpt)(opts, show(x))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pShowOpt)  #505 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def pHPrintStringOpt(  #512 (line in Coconut source)
    check: CheckColorTty,  #513 (line in Coconut source)
    opts: OutputOptions,  #514 (line in Coconut source)
    handle: Handle,  #515 (line in Coconut source)
    s: str  #516 (line in Coconut source)
    ) -> IO[Unit]:  #517 (line in Coconut source)
    """
    pHPrintStringOpt :: MonadIO m => CheckColorTty -> OutputOptions -> Handle -> String -> m ()
    """  #520 (line in Coconut source)
    return _coconut_tail_call_of(hCheckTTY(check, handle, opts).__bind__(  #521 (line in Coconut source)
        lambda opts: renderIO(handle, reAnnotateS(convertStyle, layoutString(opts, s)))  #522 (line in Coconut source)
        ).__bind__)(lambda _: hPutStrLn(handle, ""))  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pHPrintStringOpt)  #512 (line in Coconut source)


if TYPE_CHECKING:  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    def hCheckTTY(check: CheckColorTty, handle: Handle, opts: OutputOptions) -> IO[OutputOptions]:  #526 (line in Coconut source)
        """
    hCheckTTY :: MonadIO m => Handle -> OutputOptions -> m OutputOptions
    """  #526 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #526 (line in Coconut source)
            if _coconut.isinstance(check, NoCheckColor) or _coconut.isinstance(check, CheckColor):  #526 (line in Coconut source)
                pass  #526 (line in Coconut source)
            else:  #526 (line in Coconut source)
                _coconut.match_must_be_total(check)  #526 (line in Coconut source)
        if _coconut.isinstance(check, NoCheckColor):  #531 (line in Coconut source)
            return IO.__pure__(opts)  #531 (line in Coconut source)
        if _coconut.isinstance(check, CheckColor):  #532 (line in Coconut source)
            return hIsTerminalDevice(handle).__fmap__(  #532 (line in Coconut source)
                lambda found: opts if found else opts._replace(outputOptionsColorOptions=nothing))  #533 (line in Coconut source)


        raise _coconut.NotImplementedError  #526 (line in Coconut source)
else:  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    @_coconut_match_params('1 check, handle, opts', {"check": 'CheckColorTty', "handle": 'Handle', "opts": 'OutputOptions', "return": 'IO[OutputOptions]'})  #526 (line in Coconut source)
    def hCheckTTY(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #526 (line in Coconut source)
        """
    hCheckTTY :: MonadIO m => Handle -> OutputOptions -> m OutputOptions
    """  #526 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #526 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #526 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #526 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #526 (line in Coconut source)
        if not _coconut_match_check_5:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #531 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("opts" in _coconut_match_kwargs)):  #531 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #531 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("opts")  #531 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, NoCheckColor):  #531 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is NoCheckColor and _coconut.len(_coconut_match_temp_58) == 0 else _coconut_match_data_fields(_coconut_match_temp_58, NoCheckColor, 'NoCheckColor', 0)  #531 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_59  #531 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #531 (line in Coconut source)
                        if not _coconut_match_kwargs:  #531 (line in Coconut source)
                            _coconut_match_check_5 = True  #531 (line in Coconut source)
            if _coconut_match_check_5:  #531 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #531 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(opts)  #531 (line in Coconut source)

        if not _coconut_match_check_5:  #532 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #532 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("opts" in _coconut_match_kwargs)):  #532 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #532 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handle")  #532 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("opts")  #532 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, CheckColor):  #532 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is CheckColor and _coconut.len(_coconut_match_temp_61) == 0 else _coconut_match_data_fields(_coconut_match_temp_61, CheckColor, 'CheckColor', 0)  #532 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_62  #532 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_63  #532 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #532 (line in Coconut source)
                        if not _coconut_match_kwargs:  #532 (line in Coconut source)
                            _coconut_match_check_5 = True  #532 (line in Coconut source)
            if _coconut_match_check_5:  #532 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #532 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #532 (line in Coconut source)

                return _coconut_tail_call_of(hIsTerminalDevice(handle).__fmap__)(  #532 (line in Coconut source)
                    lambda found: opts if found else opts._replace(outputOptionsColorOptions=nothing))  #533 (line in Coconut source)



        if _coconut_match_check_5 is False:  #526 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hCheckTTY', _coconut_match_args, _coconut_match_kwargs)  #526 (line in Coconut source)




@_coconut_tco  #537 (line in Coconut source)
def pHPrintOpt(  #537 (line in Coconut source)
    check: CheckColorTty,  #538 (line in Coconut source)
    opts: OutputOptions,  #539 (line in Coconut source)
    handle: Handle,  #540 (line in Coconut source)
    x: T.Any  #541 (line in Coconut source)
    ) -> IO[Unit]:  #542 (line in Coconut source)
    """
    pHPrintOpt :: (MonadIO m, Show a) => CheckColorTty -> OutputOptions -> Handle -> a -> m ()
    """  #545 (line in Coconut source)
    return _coconut_tail_call_of(pHPrintStringOpt)(check, opts, handle, show(x))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pHPrintOpt)  #537 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def pPrintOpt(check: CheckColorTty, opts: OutputOptions, x: T.Any) -> IO[Unit]:  #549 (line in Coconut source)
    """
    pPrintOpt :: (MonadIO m, Show a) => CheckColorTty -> OutputOptions -> a -> m ()
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(pHPrintOpt)(check, opts, stdout, x)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pPrintOpt)  #549 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def pPrintStringOpt(check: CheckColorTty, opts: OutputOptions, s: str) -> IO[Unit]:  #556 (line in Coconut source)
    """
    pPrintStringOpt :: MonadIO m => CheckColorTty -> OutputOptions -> String -> m ()
    """  #559 (line in Coconut source)
    return _coconut_tail_call_of(pHPrintStringOpt)(check, opts, stdout, s)  #560 (line in Coconut source)


# Colors on a dark background:

#: pPrint :: (MonadIO m, Show a) => a -> m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(pPrintStringOpt)  #556 (line in Coconut source)


pPrint = _coconut_partial(pPrintOpt, CheckColor(), defaultOutputOptionsDarkBg)  #566 (line in Coconut source)

#: pHPrint :: (MonadIO m, Show a) => Handle -> a -> m ()
pHPrint = _coconut_partial(pHPrintOpt, CheckColor(), defaultOutputOptionsDarkBg)  #569 (line in Coconut source)

#: pPrintString :: MonadIO m => String -> m ()
pPrintString = _coconut_partial(pPrintStringOpt, CheckColor(), defaultOutputOptionsDarkBg)  #572 (line in Coconut source)

#: pHPrintString :: MonadIO m => Handle -> String -> m ()
pHPrintString = _coconut_partial(pHPrintStringOpt, CheckColor(), defaultOutputOptionsDarkBg)  #575 (line in Coconut source)

#: pShow :: Show a => a -> Text
pShow = _coconut_partial(pShowOpt, defaultOutputOptionsDarkBg)  #578 (line in Coconut source)

#: pString :: String -> Text
pString = _coconut_partial(pStringOpt, defaultOutputOptionsDarkBg)  #581 (line in Coconut source)


# Colors on a dark background, even if the output isn't a terminal:

#: pPrintForceColor :: (MonadIO m, Show a) => a -> m ()
pPrintForceColor = _coconut_partial(pPrintOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #587 (line in Coconut source)

#: pHPrintForceColor :: (MonadIO m, Show a) => Handle -> a -> m ()
pHPrintForceColor = _coconut_partial(pHPrintOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #590 (line in Coconut source)

#: pPrintStringForceColor :: MonadIO m => String -> m ()
pPrintStringForceColor = _coconut_partial(pPrintStringOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #593 (line in Coconut source)

#: pHPrintStringForceColor :: MonadIO m => Handle -> String -> m ()
pHPrintStringForceColor = _coconut_partial(pHPrintStringOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #596 (line in Coconut source)


# The same, by another name:

pPrintDarkBg = pPrint  #601 (line in Coconut source)
pHPrintDarkBg = pHPrint  #602 (line in Coconut source)
pPrintStringDarkBg = pPrintString  #603 (line in Coconut source)
pHPrintStringDarkBg = pHPrintString  #604 (line in Coconut source)
pShowDarkBg = pShow  #605 (line in Coconut source)
pStringDarkBg = pString  #606 (line in Coconut source)
pPrintForceColorDarkBg = pPrintForceColor  #607 (line in Coconut source)
pHPrintForceColorDarkBg = pHPrintForceColor  #608 (line in Coconut source)
pPrintStringForceColorDarkBg = pPrintStringForceColor  #609 (line in Coconut source)
pHPrintStringForceColorDarkBg = pHPrintStringForceColor  #610 (line in Coconut source)

# Colors on a light background:

#: pPrintLightBg :: (MonadIO m, Show a) => a -> m ()
pPrintLightBg = _coconut_partial(pPrintOpt, CheckColor(), defaultOutputOptionsLightBg)  #615 (line in Coconut source)

#: pHPrintLightBg :: (MonadIO m, Show a) => Handle -> a -> m ()
pHPrintLightBg = _coconut_partial(pHPrintOpt, CheckColor(), defaultOutputOptionsLightBg)  #618 (line in Coconut source)

#: pPrintStringLightBg :: MonadIO m => String -> m ()
pPrintStringLightBg = _coconut_partial(pPrintStringOpt, CheckColor(), defaultOutputOptionsLightBg)  #621 (line in Coconut source)

#: pHPrintStringLightBg :: MonadIO m => Handle -> String -> m ()
pHPrintStringLightBg = _coconut_partial(pHPrintStringOpt, CheckColor(), defaultOutputOptionsLightBg)  #624 (line in Coconut source)

#: pShowLightBg :: Show a => a -> Text
pShowLightBg = _coconut_partial(pShowOpt, defaultOutputOptionsLightBg)  #627 (line in Coconut source)

#: pStringLightBg :: String -> Text
pStringLightBg = _coconut_partial(pStringOpt, defaultOutputOptionsLightBg)  #630 (line in Coconut source)


# Colors on a light background, even if the output isn't a terminal:

#: pPrintForceColorLightBg :: (MonadIO m, Show a) => a -> m ()
pPrintForceColorLightBg = _coconut_partial(pPrintOpt, NoCheckColor(), defaultOutputOptionsLightBg)  #636 (line in Coconut source)

#: pHPrintForceColorLightBg :: (MonadIO m, Show a) => Handle -> a -> m ()
pHPrintForceColorLightBg = _coconut_partial(pHPrintOpt, NoCheckColor(), defaultOutputOptionsLightBg)  #639 (line in Coconut source)

#: pPrintStringForceColorLightBg :: MonadIO m => String -> m ()
pPrintStringForceColorLightBg = _coconut_partial(pPrintStringOpt,  #642 (line in Coconut source)
    NoCheckColor(), defaultOutputOptionsLightBg)  #643 (line in Coconut source)

#: pHPrintStringForceColorLightBg :: MonadIO m => Handle -> String -> m ()
pHPrintStringForceColorLightBg = _coconut_partial(pHPrintStringOpt,  #647 (line in Coconut source)
    NoCheckColor(), defaultOutputOptionsLightBg)  #648 (line in Coconut source)


# No colors:

#: pPrintNoColor :: (MonadIO m, Show a) => a -> m ()
pPrintNoColor = _coconut_partial(pPrintOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #655 (line in Coconut source)

#: pHPrintNoColor :: (MonadIO m, Show a) => Handle -> a -> m ()
pHPrintNoColor = _coconut_partial(pHPrintOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #658 (line in Coconut source)

#: pPrintStringNoColor :: MonadIO m => String -> m ()
pPrintStringNoColor = _coconut_partial(pPrintStringOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #661 (line in Coconut source)

#: pHPrintStringNoColor :: MonadIO m => Handle -> String -> m ()
pHPrintStringNoColor = _coconut_partial(pHPrintStringOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #664 (line in Coconut source)

#: pShowNoColor :: Show a => a -> Text
pShowNoColor = _coconut_partial(pShowOpt, defaultOutputOptionsNoColor)  #667 (line in Coconut source)

#: pStringNoColor :: String -> Text
pStringNoColor = _coconut_partial(pStringOpt, defaultOutputOptionsNoColor)  #670 (line in Coconut source)


__all__ = [  #673 (line in Coconut source)
    "pPrint",  #674 (line in Coconut source)
    "pHPrint",  #675 (line in Coconut source)
    "pPrintString",  #676 (line in Coconut source)
    "pHPrintString",  #677 (line in Coconut source)
    "pShow",  #678 (line in Coconut source)
    "pString",  #679 (line in Coconut source)
    "pPrintForceColor",  #680 (line in Coconut source)
    "pHPrintForceColor",  #681 (line in Coconut source)
    "pPrintStringForceColor",  #682 (line in Coconut source)
    "pHPrintStringForceColor",  #683 (line in Coconut source)
    "pPrintDarkBg",  #684 (line in Coconut source)
    "pHPrintDarkBg",  #685 (line in Coconut source)
    "pPrintStringDarkBg",  #686 (line in Coconut source)
    "pHPrintStringDarkBg",  #687 (line in Coconut source)
    "pShowDarkBg",  #688 (line in Coconut source)
    "pStringDarkBg",  #689 (line in Coconut source)
    "pPrintForceColorDarkBg",  #690 (line in Coconut source)
    "pHPrintForceColorDarkBg",  #691 (line in Coconut source)
    "pPrintStringForceColorDarkBg",  #692 (line in Coconut source)
    "pHPrintStringForceColorDarkBg",  #693 (line in Coconut source)
    "pPrintLightBg",  #694 (line in Coconut source)
    "pHPrintLightBg",  #695 (line in Coconut source)
    "pPrintStringLightBg",  #696 (line in Coconut source)
    "pHPrintStringLightBg",  #697 (line in Coconut source)
    "pShowLightBg",  #698 (line in Coconut source)
    "pStringLightBg",  #699 (line in Coconut source)
    "pPrintForceColorLightBg",  #700 (line in Coconut source)
    "pHPrintForceColorLightBg",  #701 (line in Coconut source)
    "pPrintStringForceColorLightBg",  #702 (line in Coconut source)
    "pHPrintStringForceColorLightBg",  #703 (line in Coconut source)
    "pPrintNoColor",  #704 (line in Coconut source)
    "pHPrintNoColor",  #705 (line in Coconut source)
    "pPrintStringNoColor",  #706 (line in Coconut source)
    "pHPrintStringNoColor",  #707 (line in Coconut source)
    "pShowNoColor",  #708 (line in Coconut source)
    "pStringNoColor",  #709 (line in Coconut source)
    "colorNull",  #710 (line in Coconut source)
    "defaultColorOptionsDarkBg",  #711 (line in Coconut source)
    "defaultColorOptionsLightBg",  #712 (line in Coconut source)
    "defaultOutputOptionsNoColor",  #713 (line in Coconut source)
    "defaultOutputOptionsDarkBg",  #714 (line in Coconut source)
    "defaultOutputOptionsLightBg",  #715 (line in Coconut source)
    "Color",  #716 (line in Coconut source)
    "Intensity",  #717 (line in Coconut source)
    "Vivid",  #718 (line in Coconut source)
    "Dull",  #719 (line in Coconut source)
    "Style",  #720 (line in Coconut source)
    "ColorOptions",  #721 (line in Coconut source)
    "convertStyle",  #722 (line in Coconut source)
    "CheckColorTty",  #723 (line in Coconut source)
    "CheckColor",  #724 (line in Coconut source)
    "NoCheckColor",  #725 (line in Coconut source)
    "StringOutputStyle",  #726 (line in Coconut source)
    "Literal",  #727 (line in Coconut source)
    "EscapeNonPrintable",  #728 (line in Coconut source)
    "DoNotEscapeNonPrintable",  #729 (line in Coconut source)
    "OutputOptions",  #730 (line in Coconut source)
    "Expr",  #731 (line in Coconut source)
    "Brackets",  #732 (line in Coconut source)
    "Braces",  #733 (line in Coconut source)
    "Parens",  #734 (line in Coconut source)
    "StringLit",  #735 (line in Coconut source)
    "CharLit",  #736 (line in Coconut source)
    "NumberLit",  #737 (line in Coconut source)
    "Other",  #738 (line in Coconut source)
    "expressionParse",  #739 (line in Coconut source)
    "Annotation",  #740 (line in Coconut source)
    "Open",  #741 (line in Coconut source)
    "Close",  #742 (line in Coconut source)
    "Comma",  #743 (line in Coconut source)
    "Quote",  #744 (line in Coconut source)
    "String",  #745 (line in Coconut source)
    "Num",  #746 (line in Coconut source)
    "prettyExprs_",  #747 (line in Coconut source)
    "prettyExprs",  #748 (line in Coconut source)
    "prettyExpr",  #749 (line in Coconut source)
    "isSimple",  #750 (line in Coconut source)
    "layoutStringAbstract",  #751 (line in Coconut source)
    "layoutString",  #752 (line in Coconut source)
    "annotateStyle",  #753 (line in Coconut source)
    "pStringOpt",  #754 (line in Coconut source)
    "pShowOpt",  #755 (line in Coconut source)
    "pHPrintStringOpt",  #756 (line in Coconut source)
    "hCheckTTY",  #757 (line in Coconut source)
    "pHPrintOpt",  #758 (line in Coconut source)
    "pPrintOpt",  #759 (line in Coconut source)
    "pPrintStringOpt"]  #760 (line in Coconut source)
