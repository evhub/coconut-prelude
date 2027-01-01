#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3c6e9fdc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Data/GraphViz/Attributes/Colors/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Attributes.Colors: colors, which are numbers or names. What a
name means depends on the color scheme, which a ColorScheme attribute sets,
so a name from another one is written as "/svg/red".
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)


from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.instances import noInstance  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Colour import AlphaColour  #14 (line in Coconut source)
from prelude.Data.Colour import Colour  #14 (line in Coconut source)
from prelude.Data.Colour import alphaChannel  #14 (line in Coconut source)
from prelude.Data.Colour import black  #14 (line in Coconut source)
from prelude.Data.Colour import darken  #14 (line in Coconut source)
from prelude.Data.Colour import opaque  #14 (line in Coconut source)
from prelude.Data.Colour import over  #14 (line in Coconut source)
from prelude.Data.Colour import withOpacity  #14 (line in Coconut source)
from prelude.Data.Colour.RGBSpace.HSV import hsv  #24 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB  #25 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24  #25 (line in Coconut source)
from prelude.Data.Colour.SRGB import toSRGB24  #25 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors.Brewer import BC  #26 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors.SVG import SVGName  #27 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors.SVG import svgColour  #27 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors.X11 import Transparent  #28 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors.X11 import X11Name  #28 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors.X11 import x11Colour  #28 (line in Coconut source)
from prelude.Data.GraphViz.Internal import ColorScheme as Scheme  #29 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Brewer  #30 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import ColorScheme  #30 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import getColorScheme  #31 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import Parse  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import both  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import character  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import failBad  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import ignoreSep  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import matching  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import oneOf  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import optional  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import optionalQuoted  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parse  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseColorScheme  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseComma  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseInt  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseUnqt  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseUnqtList  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import quotedParse  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import sepBy1  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import string  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import then  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import whitespace  #32 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import whitespace1  #32 (line in Coconut source)
from prelude.Data.GraphViz.Printing import DotCode  #55 (line in Coconut source)
from prelude.Data.GraphViz.Printing import dquotes  #55 (line in Coconut source)
from prelude.Data.GraphViz.Printing import hcat  #55 (line in Coconut source)
from prelude.Data.GraphViz.Printing import listToDotOr  #55 (line in Coconut source)
from prelude.Data.GraphViz.Printing import printColorScheme  #55 (line in Coconut source)
from prelude.Data.GraphViz.Printing import separated  #55 (line in Coconut source)
from prelude.Data.GraphViz.Printing import text  #55 (line in Coconut source)
from prelude.Data.GraphViz.Printing import toDot  #55 (line in Coconut source)
from prelude.Data.GraphViz.Printing import unqtDot  #55 (line in Coconut source)


@deriving(Ord)  #68 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Color'))  #69 (line in Coconut source)
class _coconut_union_Color(_coconut.union_base):  #69 (line in Coconut source)
    """
    data Color = RGB  {red, green, blue :: Word8}
               | RGBA {red, green, blue, alpha :: Word8}
               | HSV  {hue, saturation, value :: Double}
               | X11Color X11Color | SVGColor SVGColor | BrewerColor BrewerColor
    -- HSV's are all from 0 to 1. The names are Colors.X11's, Colors.SVG's, and
    --  BCs of Colors.Brewer
    """  #77 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RGB], _coconut.typing.Type[RGBA], _coconut.typing.Type[HSV], _coconut.typing.Type[X11Color], _coconut.typing.Type[SVGColor], _coconut.typing.Type[BrewerColor]], ...]]'  #69 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #69 (line in Coconut source)
    else:  #69 (line in Coconut source)
        _coconut_union_variants = ('RGB', 'RGBA', 'HSV', 'X11Color', 'SVGColor', 'BrewerColor')  #69 (line in Coconut source)

    if TYPE_CHECKING:  #86 (line in Coconut source)
        @_coconut_tco  #86 (line in Coconut source)
        def __unqtDot__(self: Color) -> DotCode:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)

            _coconut_case_item_0 = self  #88 (line in Coconut source)
            if _coconut.bool():  #88 (line in Coconut source)
                rgb = _coconut_sentinel  #88 (line in Coconut source)
                assert (_coconut.isinstance(_coconut_case_item_0, RGB) or _coconut.isinstance(_coconut_case_item_0, RGBA))  #88 (line in Coconut source)
                return text("#" + bytes(rgb).hex())  #88 (line in Coconut source)
            if _coconut.isinstance(self, HSV):  #89 (line in Coconut source)
                h = self.hue  #89 (line in Coconut source)
                s = self.saturation  #89 (line in Coconut source)
                v = self.value  #89 (line in Coconut source)
                return separated(text(","), map(unqtDot, (h, s, v)))  #89 (line in Coconut source)
            _coconut_case_self_0 = _coconut_sentinel  #90 (line in Coconut source)
            return _print_name(False, _coconut_case_self_0)  #90 (line in Coconut source)

    else:  #86 (line in Coconut source)
        @_coconut_tco  #86 (line in Coconut source)
        @_coconut_match_params('0 self', {"return": 'DotCode'}, classdict=_coconut.locals())  #86 (line in Coconut source)
        def __unqtDot__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #86 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #86 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
            if not _coconut_match_check_0:  #88 (line in Coconut source)
                if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    _coconut_match_check_0 = False  #88 (line in Coconut source)
                    if not _coconut_match_check_0:  #88 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, RGB):  #88 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, RGB, 'RGB', 0, star=True)  #88 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #88 (line in Coconut source)
                                _coconut_match_set_name_rgb = _coconut_match_temp_1[0:]  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                        if _coconut_match_check_0:  #88 (line in Coconut source)
                            rgb = _coconut_match_set_name_rgb  #88 (line in Coconut source)

                    if not _coconut_match_check_0:  #88 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0  #88 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, RGBA):  #88 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, RGBA, 'RGBA', 0, star=True)  #88 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #88 (line in Coconut source)
                                _coconut_match_set_name_rgb = _coconut_match_temp_3[0:]  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                        if _coconut_match_check_0:  #88 (line in Coconut source)
                            rgb = _coconut_match_set_name_rgb  #88 (line in Coconut source)

                if _coconut_match_check_0:  #88 (line in Coconut source)

                    return _coconut_tail_call_of(text)("#" + bytes(rgb).hex())  #88 (line in Coconut source)

            if not _coconut_match_check_0:  #89 (line in Coconut source)
                if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #89 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, HSV):  #89 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, HSV, 'HSV', 3)  #89 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #89 (line in Coconut source)
                            _coconut_match_set_name_h = _coconut_match_temp_5[0]  #89 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_5[1]  #89 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_5[2]  #89 (line in Coconut source)
                            if not _coconut_match_kwargs:  #89 (line in Coconut source)
                                _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)
                    h = _coconut_match_set_name_h  #89 (line in Coconut source)
                    s = _coconut_match_set_name_s  #89 (line in Coconut source)
                    v = _coconut_match_set_name_v  #89 (line in Coconut source)

                    return _coconut_tail_call_of(separated)(text(","), map(unqtDot, (h, s, v)))  #89 (line in Coconut source)

            if not _coconut_match_check_0:  #90 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #90 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_6  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    self = _coconut_match_set_name_self  #90 (line in Coconut source)

                    return _coconut_tail_call_of(_print_name)(False, self)  #90 (line in Coconut source)


            if _coconut_match_check_0 is False:  #86 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __unqtDot__', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




    if TYPE_CHECKING:  #92 (line in Coconut source)
        @_coconut_tco  #92 (line in Coconut source)
        def __toDot__(self: Color) -> DotCode:  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)

            if (_coconut.isinstance(self, X11Color) or _coconut.isinstance(self, SVGColor) or _coconut.isinstance(self, BrewerColor)):  #95 (line in Coconut source)
                _coconut_case_self_1 = self  #96 (line in Coconut source)
                return _print_name(True, _coconut_case_self_1)  #96 (line in Coconut source)
            return dquotes(unqtDot(self))  #97 (line in Coconut source)

    else:  #92 (line in Coconut source)
        @_coconut_tco  #92 (line in Coconut source)
        @_coconut_match_params('0 self', {"return": 'DotCode'}, classdict=_coconut.locals())  #92 (line in Coconut source)
        def __toDot__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #92 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #92 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
            if not _coconut_match_check_1:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #94 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_7  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_1 = True  #94 (line in Coconut source)
                if _coconut_match_check_1:  #94 (line in Coconut source)
                    _coconut_match_check_1 = False  #94 (line in Coconut source)
                    if not _coconut_match_check_1:  #94 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, X11Color):  #94 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, X11Color, 'X11Color', 1)  #94 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #94 (line in Coconut source)
                                _coconut_match_check_1 = True  #94 (line in Coconut source)

                    if not _coconut_match_check_1:  #94 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7  #94 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, SVGColor):  #94 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, SVGColor, 'SVGColor', 1)  #94 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #94 (line in Coconut source)
                                _coconut_match_check_1 = True  #94 (line in Coconut source)

                    if not _coconut_match_check_1:  #94 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_7  #94 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, BrewerColor):  #94 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, BrewerColor, 'BrewerColor', 1)  #94 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #94 (line in Coconut source)
                                _coconut_match_check_1 = True  #94 (line in Coconut source)

                if _coconut_match_check_1:  #94 (line in Coconut source)
                    self = _coconut_match_set_name_self  #94 (line in Coconut source)

                    return _coconut_tail_call_of(_print_name)(True, self)  #96 (line in Coconut source)

            if not _coconut_match_check_1:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #97 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_13  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_1 = True  #97 (line in Coconut source)
                if _coconut_match_check_1:  #97 (line in Coconut source)
                    self = _coconut_match_set_name_self  #97 (line in Coconut source)

                    return _coconut_tail_call_of(dquotes)(unqtDot(self))  #97 (line in Coconut source)


            if _coconut_match_check_1 is False:  #92 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toDot__', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




    @staticmethod  #99 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def __unqtListToDot__(colors: _coconut.typing.Sequence[Color]) -> DotCode:  #100 (line in Coconut source)
        return _coconut_tail_call_of(separated)(text(":"), map(unqtDot, colors))  #101 (line in Coconut source)


    @staticmethod  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def __listToDot__(colors: _coconut.typing.Sequence[Color]) -> DotCode:  #104 (line in Coconut source)
        return _coconut_tail_call_of(listToDotOr)(colors)  #104 (line in Coconut source)


    @staticmethod  #106 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def __parseUnqt__() -> Parse[Color]:  #107 (line in Coconut source)
        return _coconut_tail_call_of(oneOf)([_hex_color, _hsv_color, _color_name(False)])  #108 (line in Coconut source)


    @staticmethod  #110 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def __parse__() -> Parse[Color]:  #111 (line in Coconut source)
        return _coconut_tail_call_of(quotedParse(parseUnqt(Color)).onFail)(_color_name(True))  #112 (line in Coconut source)


    @staticmethod  #114 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def __parseUnqtList__() -> Parse[T.List[Color]]:  #115 (line in Coconut source)
        return _coconut_tail_call_of(sepBy1(parseUnqt(Color), character(":")).onFail)(_bad_list("Colors"))  #116 (line in Coconut source)


    @staticmethod  #118 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def __parseList__() -> Parse[T.List[Color]]:  #119 (line in Coconut source)
        return _coconut_tail_call_of(oneOf)([  #120 (line in Coconut source)
            _color_name(True).__fmap__(lambda color: [color,]),  #121 (line in Coconut source)
            quotedParse(parseUnqtList(Color)),  #122 (line in Coconut source)
            _bad_list("Colors")])  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #69 (line in Coconut source)
class RGB(_coconut_union_Color, _coconut.NamedTuple("RGB", [("red", 'int'), ("green", 'int'), ("blue", 'int')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        red: int  #78 (line in Coconut source)
        green: int  #78 (line in Coconut source)
        blue: int  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue,) = _coconut.data_field_getters(3)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue'))  #78 (line in Coconut source)
class RGBA(_coconut_union_Color, _coconut.NamedTuple("RGBA", [("red", 'int'), ("green", 'int'), ("blue", 'int'), ("alpha", 'int')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue', 'alpha')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        red: int  #79 (line in Coconut source)
        green: int  #79 (line in Coconut source)
        blue: int  #79 (line in Coconut source)
        alpha: int  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue, alpha,) = _coconut.data_field_getters(4)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue', 'alpha'))  #79 (line in Coconut source)
class HSV(_coconut_union_Color, _coconut.NamedTuple("HSV", [("hue", 'float'), ("saturation", 'float'), ("value", 'float')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('hue', 'saturation', 'value')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        hue: float  #80 (line in Coconut source)
        saturation: float  #80 (line in Coconut source)
        value: float  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hue, saturation, value,) = _coconut.data_field_getters(3)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hue', 'saturation', 'value'))  #80 (line in Coconut source)
class X11Color(_coconut_union_Color, _coconut.NamedTuple("X11Color", [("name", 'X11Name')]), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('name',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        name: X11Name  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #81 (line in Coconut source)
class SVGColor(_coconut_union_Color, _coconut.NamedTuple("SVGColor", [("name", 'SVGName')]), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('name',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        name: SVGName  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #82 (line in Coconut source)
class BrewerColor(_coconut_union_Color, _coconut.NamedTuple("BrewerColor", [("color", 'BC')]), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('color',)  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        color: BC  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color',))  #83 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    Color: _coconut.typing.TypeAlias = RGB | RGBA | HSV | X11Color | SVGColor | BrewerColor  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (RGB, RGBA, HSV, X11Color, SVGColor, BrewerColor)  #69 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #69 (line in Coconut source)
    Color = _coconut_union_Color  #69 (line in Coconut source)

@do  #127 (line in Coconut source)
@_coconut_lazy_annotated  #128 (line in Coconut source)
async def _bad_list(what: str) -> Parse[T.Any]:  #128 (line in Coconut source)
    scheme = await getColorScheme  #129 (line in Coconut source)
    return failBad(f"Error parsing a list of {what} with color scheme of {scheme}")  #130 (line in Coconut source)


# Names:



@_coconut_tco  #136 (line in Coconut source)
def _scheme_and_name(color: T.Any) -> (_coconut.typing.Tuple[ColorScheme, DotCode]):  #136 (line in Coconut source)
    _coconut_case_match_to_0 = color  #137 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #138 (line in Coconut source)
    if TYPE_CHECKING:  #138 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #138 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #138 (line in Coconut source)
        name = _coconut.unmatched  #138 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, X11Color):  #138 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_case_match_to_0, X11Color, 'X11Color', 1)  #138 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #138 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_14[0]  #138 (line in Coconut source)
            _coconut_case_match_check_0 = True  #138 (line in Coconut source)
    if _coconut_case_match_check_0:  #138 (line in Coconut source)
        name = _coconut_match_set_name_name  #138 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
        return (Scheme.X11(), unqtDot(name))  #138 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #139 (line in Coconut source)
            name = _coconut.unmatched  #139 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SVGColor):  #139 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_case_match_to_0, SVGColor, 'SVGColor', 1)  #139 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #139 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_15[0]  #139 (line in Coconut source)
                _coconut_case_match_check_0 = True  #139 (line in Coconut source)
        if _coconut_case_match_check_0:  #139 (line in Coconut source)
            name = _coconut_match_set_name_name  #139 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
            return (Scheme.SVG(), unqtDot(name))  #139 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #140 (line in Coconut source)
        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #140 (line in Coconut source)
            _coconut_match_set_name_scheme = _coconut.unmatched  #140 (line in Coconut source)
            _coconut_match_set_name_number = _coconut.unmatched  #140 (line in Coconut source)
            scheme = _coconut.unmatched  #140 (line in Coconut source)
            number = _coconut.unmatched  #140 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, BrewerColor):  #140 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_case_match_to_0, BrewerColor, 'BrewerColor', 1)  #140 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #140 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, BC if TYPE_CHECKING or _coconut_type(BC) is _coconut_type else _coconut_checkable(BC)):  #140 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, BC, 'BC', 2)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_scheme = _coconut_match_temp_18[0]  #140 (line in Coconut source)
                        _coconut_match_set_name_number = _coconut_match_temp_18[1]  #140 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #140 (line in Coconut source)
        if _coconut_case_match_check_0:  #140 (line in Coconut source)
            scheme = _coconut_match_set_name_scheme  #140 (line in Coconut source)
            number = _coconut_match_set_name_number  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
            return (Brewer(scheme), unqtDot(number))  #140 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        assert not _coconut.isinstance(color, (X11Color, SVGColor))  #141 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("NamedColor", color)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scheme_and_name)  #136 (line in Coconut source)


@do  #144 (line in Coconut source)
@_coconut_lazy_annotated  #145 (line in Coconut source)
async def _print_name(quotes: bool, color: Color) -> DotCode:  #145 (line in Coconut source)
    """A color's name, with its scheme if that isn't the current one."""  #146 (line in Coconut source)
    scheme, name = _scheme_and_name(color)  #147 (line in Coconut source)
    current = await getColorScheme  #148 (line in Coconut source)
    if scheme == current:  #149 (line in Coconut source)
        return name  #150 (line in Coconut source)
    full = hcat([text("/"), printColorScheme(False, scheme), text("/"), name])  #151 (line in Coconut source)
    return dquotes(full) if quotes else full  #152 (line in Coconut source)



if TYPE_CHECKING:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def _names_in(scheme: ColorScheme) -> Parse[Color]:  #155 (line in Coconut source)
        """The names of a color scheme, or a palette's numbers."""  #155 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #155 (line in Coconut source)
            if _coconut.isinstance(scheme, _coconut.unhandled_data_type(Scheme.X11, 0)[0] or Scheme.X11) or _coconut.isinstance(scheme, _coconut.unhandled_data_type(Scheme.SVG, 0)[0] or Scheme.SVG) or _coconut.isinstance(scheme, _coconut.unhandled_data_type(Brewer, 1)[0] or Brewer):  #155 (line in Coconut source)
                pass  #155 (line in Coconut source)
            else:  #155 (line in Coconut source)
                _coconut.match_must_be_total(scheme)  #155 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Scheme.X11, 'Scheme.X11', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Scheme.SVG, 'Scheme.SVG', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Brewer, 'Brewer', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Scheme.X11, _coconut.typing.cast(Scheme.X11, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #158 (line in Coconut source)
        if _coconut.is_instance(scheme, _coconut_case_instance_0):  #158 (line in Coconut source)
            return parseUnqt(X11Name).__fmap__(X11Color)  #158 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Scheme.SVG, _coconut.typing.cast(Scheme.SVG, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(scheme, _coconut_case_instance_1):  #159 (line in Coconut source)
            return parseUnqt(SVGName).__fmap__(SVGColor)  #159 (line in Coconut source)
        if _coconut.isinstance(scheme, Brewer):  #160 (line in Coconut source)
            _coconut_case_scheme_0 = _coconut.data_fields_tuple(_coconut.fields_of(Brewer)(scheme))[0]  #160 (line in Coconut source)
            return parseInt.__fmap__(_coconut_base_compose(_coconut_partial(BC, _coconut_case_scheme_0), (BrewerColor, 0, False)))  #160 (line in Coconut source)


        raise _coconut.NotImplementedError  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('1 scheme', {"scheme": 'ColorScheme', "return": 'Parse[Color]'})  #155 (line in Coconut source)
    def _names_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """The names of a color scheme, or a palette's numbers."""  #155 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        if not _coconut_match_check_2:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #158 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_19, Scheme.X11):  #158 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Scheme.X11, 'Scheme.X11', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_2 = True  #158 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #158 (line in Coconut source)
                        _coconut_match_check_2 = None  #158 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, Scheme.X11, 'Scheme.X11', 0, ())  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)

                return _coconut_tail_call_of(parseUnqt(X11Name).__fmap__)(X11Color)  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_21, Scheme.SVG):  #159 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Scheme.SVG, 'Scheme.SVG', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_2 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #159 (line in Coconut source)
                        _coconut_match_check_2 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, Scheme.SVG, 'Scheme.SVG', 0, ())  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)

                return _coconut_tail_call_of(parseUnqt(SVGName).__fmap__)(SVGColor)  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Brewer if TYPE_CHECKING or _coconut_type(Brewer) is _coconut_type else _coconut_checkable(Brewer)):  #160 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Brewer, 'Brewer', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_scheme = _coconut_match_temp_24[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #160 (line in Coconut source)
                        _coconut_match_check_2 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, Brewer, 'Brewer', 1, ())  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                scheme = _coconut_match_set_name_scheme  #160 (line in Coconut source)

                return _coconut_tail_call_of(parseInt.__fmap__)(_coconut_base_compose(_coconut_partial(BC, scheme), (BrewerColor, 0, False)))  #160 (line in Coconut source)



        if not _coconut_match_check_2:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _names_in', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #155 (line in Coconut source)




@do  #163 (line in Coconut source)
@_coconut_lazy_annotated  #164 (line in Coconut source)
async def _color_name(quotes: bool) -> Parse[Color]:  #164 (line in Coconut source)
    """
    A name that's in the current scheme, or after //; one with its scheme; or
    one of X11's, after a / or if the scheme is a palette, where they're all
    numbers.
    """  #169 (line in Coconut source)
    scheme = await getColorScheme  #170 (line in Coconut source)
    quoted = quotedParse if quotes else ident  #171 (line in Coconut source)
    here = _names_in(scheme)  #172 (line in Coconut source)
    x11 = _names_in(Scheme.X11())  #173 (line in Coconut source)
    return oneOf([  #174 (line in Coconut source)
        optionalQuoted(here) if quotes else here,  #175 (line in Coconut source)
        quoted(then(string("//"), here)),  #176 (line in Coconut source)
        quoted(  #177 (line in Coconut source)
            then(character("/"), (_then_slash)(parseColorScheme(False))).__bind__(  #178 (line in Coconut source)
                _names_in)),  #179 (line in Coconut source)
        quoted(then(character("/"), x11)), *(  #182 (line in Coconut source)
            [optionalQuoted(x11) if quotes else x11,] if  #184 (line in Coconut source)
            (isinstance)(scheme, Brewer) else [])])  #185 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def _then_slash(p: Parse[_coconut_typevar_A_0]) -> Parse[_coconut_typevar_A_0]:  #191 (line in Coconut source)
    return _coconut_tail_call_of(ignoreSep)(  #191 (line in Coconut source)
        lambda x, _: x, p, whitespace, character("/"))  #192 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then_slash)  #191 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _from_hex(s: str) -> Parse[Color]:  #199 (line in Coconut source)
    _coconut_case_match_to_1 = (tuple)(bytes.fromhex(s[1:]))  #200 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #201 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #201 (line in Coconut source)
        if TYPE_CHECKING:  #201 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #201 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #201 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #201 (line in Coconut source)
            _coconut_match_set_name_g = _coconut.unmatched  #201 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #201 (line in Coconut source)
            r = _coconut.unmatched  #201 (line in Coconut source)
            g = _coconut.unmatched  #201 (line in Coconut source)
            b = _coconut.unmatched  #201 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3):  #201 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_case_match_to_1[0]  #201 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_case_match_to_1[1]  #201 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_case_match_to_1[2]  #201 (line in Coconut source)
            _coconut_case_match_check_1 = True  #201 (line in Coconut source)
        if _coconut_case_match_check_1:  #201 (line in Coconut source)
            r = _coconut_match_set_name_r  #201 (line in Coconut source)
            g = _coconut_match_set_name_g  #201 (line in Coconut source)
            b = _coconut_match_set_name_b  #201 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #201 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (r, g, b)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #201 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #201 (line in Coconut source)
        return _coconut_tail_call_of(Parse.__pure__)(RGB(r, g, b))  #201 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 4:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #202 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #202 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #202 (line in Coconut source)
                _coconut_match_set_name_g = _coconut.unmatched  #202 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #202 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #202 (line in Coconut source)
                r = _coconut.unmatched  #202 (line in Coconut source)
                g = _coconut.unmatched  #202 (line in Coconut source)
                b = _coconut.unmatched  #202 (line in Coconut source)
                a = _coconut.unmatched  #202 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 4):  #202 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_case_match_to_1[0]  #202 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_case_match_to_1[1]  #202 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_case_match_to_1[2]  #202 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_case_match_to_1[3]  #202 (line in Coconut source)
                _coconut_case_match_check_1 = True  #202 (line in Coconut source)
            if _coconut_case_match_check_1:  #202 (line in Coconut source)
                r = _coconut_match_set_name_r  #202 (line in Coconut source)
                g = _coconut_match_set_name_g  #202 (line in Coconut source)
                b = _coconut_match_set_name_b  #202 (line in Coconut source)
                a = _coconut_match_set_name_a  #202 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #202 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (r, g, b, a)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #202 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #202 (line in Coconut source)
            return _coconut_tail_call_of(Parse.__pure__)(RGBA(r, g, b, a))  #202 (line in Coconut source)
    return _coconut_tail_call_of(failBad)(f"Not a valid hex Color specification: {s}")  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_hex)  #199 (line in Coconut source)


_hex_color: Parse[Color] = matching(r"#(?:[0-9A-Fa-f]{2})+", "a hex color").__bind__(  #206 (line in Coconut source)
    _from_hex)  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)

_hsv_separator = then(parseComma, whitespace).onFail(whitespace1)  #210 (line in Coconut source)

_hsv_color: Parse[Color] = ignoreSep(  #212 (line in Coconut source)
    lambda h, sv: HSV(h, *sv),  #213 (line in Coconut source)
    parseUnqt(float),  #214 (line in Coconut source)
    _hsv_separator,  #215 (line in Coconut source)
    ignoreSep(lambda s, v: (s, v), parseUnqt(float), _hsv_separator, parseUnqt(float)))  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)


# Lists of colors, for gradients and stripes:


@deriving(Ord)  #223 (line in Coconut source)
class WC(_coconut.NamedTuple("WC", [("wColor", 'Color'), ("weighting", 'Maybe[float]')])):  #224 (line in Coconut source)
    """
    data WeightedColor = WC {wColor :: Color, weighting :: Maybe Double}
    -- a color and how much of the whole it takes up, from 0 to 1
    """  #228 (line in Coconut source)

    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('wColor', 'weighting')  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        wColor: Color  #224 (line in Coconut source)
        weighting: Maybe[float]  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (wColor, weighting,) = _coconut.data_field_getters(2)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
    def __new__(cls, wColor: Color, weighting: Maybe[float]=nothing):  #224 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (wColor, weighting))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #224 (line in Coconut source)
        _field_defaults = {"weighting": __new__.__defaults__[0]}  #224 (line in Coconut source)

    @_coconut_tco  #230 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #230 (line in Coconut source)
        _coconut_case_match_to_2 = self.weighting  #231 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #232 (line in Coconut source)
            _coconut_match_set_name_weight = _coconut.unmatched  #232 (line in Coconut source)
            weight = _coconut.unmatched  #232 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #232 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #232 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_match_temp_25[0]  #232 (line in Coconut source)
                _coconut_case_match_check_2 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_2:  #232 (line in Coconut source)
            weight = _coconut_match_set_name_weight  #232 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #232 (line in Coconut source)
            return _coconut_tail_call_of(hcat)([unqtDot(self.wColor), text(";"), unqtDot(weight)])  #232 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #233 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #233 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                if _coconut_match_temp_26 is not None:  #233 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #233 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #233 (line in Coconut source)
                return _coconut_tail_call_of(unqtDot)(self.wColor)  #233 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #231 (line in Coconut source)
                    _coconut.match_already_handled()  #231 (line in Coconut source)
                else:  #231 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #231 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #231 (line in Coconut source)

        raise _coconut_MatchError('match self.weighting:', _coconut_case_match_to_2)  #231 (line in Coconut source)


    @_coconut_tco  #235 (line in Coconut source)
    def __toDot__(self) -> DotCode:  #235 (line in Coconut source)
        if self.weighting == nothing:  #236 (line in Coconut source)
            return _coconut_tail_call_of(toDot)(self.wColor)  #236 (line in Coconut source)
        return _coconut_tail_call_of(dquotes)(unqtDot(self))  #236 (line in Coconut source)


    @staticmethod  #238 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def __unqtListToDot__(colors: _coconut.typing.Sequence[WC]) -> DotCode:  #239 (line in Coconut source)
        return _coconut_tail_call_of(separated)(text(":"), map(unqtDot, colors))  #240 (line in Coconut source)


    @staticmethod  #242 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def __listToDot__(colors: _coconut.typing.Sequence[WC]) -> DotCode:  #243 (line in Coconut source)
        return _coconut_tail_call_of(listToDotOr)(colors)  #243 (line in Coconut source)


    @staticmethod  #245 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def __parseUnqt__() -> Parse[WC]:  #246 (line in Coconut source)
        return _coconut_tail_call_of(both)(WC, parseUnqt(Color), optional(then(character(";"), parseUnqt(float))))  #247 (line in Coconut source)


    @staticmethod  #249 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def __parse__() -> Parse[WC]:  #250 (line in Coconut source)
        return _coconut_tail_call_of(quotedParse(parseUnqt(WC)).onFail)(parse(Color).__fmap__(toWC))  #251 (line in Coconut source)


    @staticmethod  #253 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    def __parseUnqtList__() -> Parse[T.List[WC]]:  #254 (line in Coconut source)
        return _coconut_tail_call_of(sepBy1(parseUnqt(WC), character(":")).onFail)(_bad_list("weighted Colors"))  #255 (line in Coconut source)


    @staticmethod  #257 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    def __parseList__() -> Parse[T.List[WC]]:  #258 (line in Coconut source)
        return _coconut_tail_call_of(oneOf)([  #259 (line in Coconut source)
            quotedParse(parseUnqtList(WC)),  #260 (line in Coconut source)
            parse(Color).__fmap__(lambda color: [toWC(color),]),  #261 (line in Coconut source)
            _bad_list("weighted Colors")])  #262 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('wColor', 'weighting'))  #259 (line in Coconut source)

if TYPE_CHECKING:  #266 (line in Coconut source)
    WeightedColor = _coconut.TypeAliasType("WeightedColor", 'WC')  # type: _coconut.typing.TypeAlias  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    WeightedColor = _coconut_type_alias('WeightedColor', 'WC', _coconut.globals())  #266 (line in Coconut source)

if TYPE_CHECKING:  #267 (line in Coconut source)
    ColorList = _coconut.TypeAliasType("ColorList", '_coconut.typing.Sequence[WC]')  # type: _coconut.typing.TypeAlias  #267 (line in Coconut source)
else:  #267 (line in Coconut source)
    ColorList = _coconut_type_alias('ColorList', '_coconut.typing.Sequence[WC]', _coconut.globals())  #267 (line in Coconut source)



@_coconut_tco  #270 (line in Coconut source)
def toWC(color: Color) -> WC:  #270 (line in Coconut source)
    """
    toWC :: Color -> WeightedColor
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(WC)(color, nothing)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWC)  #270 (line in Coconut source)


def toColorList(colors: _coconut.typing.Iterable[Color]) -> T.List[WC]:  #277 (line in Coconut source)
    """
    toColorList :: [Color] -> ColorList
    """  #280 (line in Coconut source)
    return [toWC(color) for color in colors]  #281 (line in Coconut source)


# The class NamedColor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toColorList)  #277 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def toColor(name: T.Any) -> Color:  #287 (line in Coconut source)
    """
    toColor :: NamedColor nc => nc -> Color
    -- also takes a Color, or a Data.Colour
    """  #291 (line in Coconut source)
    _coconut_case_match_to_3 = name  #292 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #293 (line in Coconut source)
    if TYPE_CHECKING:  #293 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #293 (line in Coconut source)
    if (isinstance)(_coconut_case_match_to_3, X11Name):  #293 (line in Coconut source)
        _coconut_case_match_check_3 = True  #293 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #293 (line in Coconut source)
        if TYPE_CHECKING:  #293 (line in Coconut source)
            assert _coconut.isinstance(name, X11Name)  #293 (line in Coconut source)
        return X11Color(name)  #293 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #294 (line in Coconut source)
        if TYPE_CHECKING:  #294 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #294 (line in Coconut source)
        if (isinstance)(_coconut_case_match_to_3, SVGName):  #294 (line in Coconut source)
            _coconut_case_match_check_3 = True  #294 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #294 (line in Coconut source)
            if TYPE_CHECKING:  #294 (line in Coconut source)
                assert _coconut.isinstance(name, SVGName)  #294 (line in Coconut source)
            return SVGColor(name)  #294 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #295 (line in Coconut source)
        if (isinstance)(_coconut_case_match_to_3, BC):  #295 (line in Coconut source)
            _coconut_case_match_check_3 = True  #295 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                assert _coconut.isinstance(name, BC)  #295 (line in Coconut source)
            return BrewerColor(name)  #295 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #296 (line in Coconut source)
        if (isinstance)(_coconut_case_match_to_3, Color):  #296 (line in Coconut source)
            _coconut_case_match_check_3 = True  #296 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                assert _coconut.isinstance(name, Color)  #296 (line in Coconut source)
            return name  #296 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #297 (line in Coconut source)
        if TYPE_CHECKING:  #297 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #297 (line in Coconut source)
        if (isinstance)(_coconut_case_match_to_3, Colour):  #297 (line in Coconut source)
            _coconut_case_match_check_3 = True  #297 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #297 (line in Coconut source)
            if TYPE_CHECKING:  #297 (line in Coconut source)
                assert _coconut.isinstance(name, Colour)  #297 (line in Coconut source)
            return _coconut_tail_call_of(fromColour)(name)  #297 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #298 (line in Coconut source)
        if TYPE_CHECKING:  #298 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #298 (line in Coconut source)
        if (isinstance)(_coconut_case_match_to_3, AlphaColour):  #298 (line in Coconut source)
            _coconut_case_match_check_3 = True  #298 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                assert _coconut.isinstance(name, AlphaColour)  #298 (line in Coconut source)
            return _coconut_tail_call_of(fromAColour)(name)  #298 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #299 (line in Coconut source)
        _coconut_case_match_check_3 = True  #299 (line in Coconut source)
        if _coconut_case_match_check_3 and not ((defines)(name, "__toColor__")):  #299 (line in Coconut source)
            _coconut_case_match_check_3 = False  #299 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                assert (defines)(name, "__toColor__")  #299 (line in Coconut source)
            return _coconut_tail_call_of(method(name, "__toColor__"))()  #299 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("NamedColor", name)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toColor)  #287 (line in Coconut source)


def colorScheme(name: T.Any) -> ColorScheme:  #303 (line in Coconut source)
    """
    colorScheme :: NamedColor nc => nc -> ColorScheme
    """  #306 (line in Coconut source)
    return _scheme_and_name(toColor(name))[0]  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colorScheme)  #303 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def toWColor(name: T.Any) -> WC:  #310 (line in Coconut source)
    """
    toWColor :: NamedColor nc => nc -> WeightedColor
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of((toWC))(toColor(name))  #314 (line in Coconut source)


# Data.Colour's colors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWColor)  #310 (line in Coconut source)


if TYPE_CHECKING:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    def toColour(color: Color) -> Maybe[AlphaColour]:  #320 (line in Coconut source)
        """
    toColour :: Color -> Maybe (AlphaColour Double)
    -- Nothing for the colors of palettes
    """  #320 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #320 (line in Coconut source)
            if _coconut.isinstance(color, RGB) or _coconut.isinstance(color, RGBA) or _coconut.isinstance(color, HSV) or _coconut.isinstance(color, X11Color) or _coconut.isinstance(color, SVGColor) or _coconut.isinstance(color, BrewerColor):  #320 (line in Coconut source)
                pass  #320 (line in Coconut source)
            else:  #320 (line in Coconut source)
                _coconut.match_must_be_total(color)  #320 (line in Coconut source)
        if _coconut.isinstance(color, RGB):  #326 (line in Coconut source)
            _coconut_case_r_0 = color.red  #326 (line in Coconut source)
            _coconut_case_g_0 = color.green  #326 (line in Coconut source)
            _coconut_case_b_0 = color.blue  #326 (line in Coconut source)
            return Just(opaque(sRGB24(_coconut_case_r_0, _coconut_case_g_0, _coconut_case_b_0)))  #326 (line in Coconut source)
        if _coconut.isinstance(color, RGBA):  #327 (line in Coconut source)
            _coconut_case_r_1 = color.red  #327 (line in Coconut source)
            _coconut_case_g_1 = color.green  #327 (line in Coconut source)
            _coconut_case_b_1 = color.blue  #327 (line in Coconut source)
            a = color.alpha  #327 (line in Coconut source)
            return Just((withOpacity)(sRGB24(_coconut_case_r_1, _coconut_case_g_1, _coconut_case_b_1), (a / 255)))  #327 (line in Coconut source)
        if _coconut.isinstance(color, HSV):  #328 (line in Coconut source)
            h = color.hue  #328 (line in Coconut source)
            s = color.saturation  #328 (line in Coconut source)
            v = color.value  #328 (line in Coconut source)
            return Just(opaque(sRGB(*T.cast(T.Any, hsv(h * 360, s, v)))))  #328 (line in Coconut source)
        if _coconut.isinstance(color, X11Color):  #329 (line in Coconut source)
            _coconut_case_name_0 = color.name  #329 (line in Coconut source)
            return Just(x11Colour(_coconut_case_name_0))  #329 (line in Coconut source)
        if _coconut.isinstance(color, SVGColor):  #330 (line in Coconut source)
            _coconut_case_name_1 = color.name  #330 (line in Coconut source)
            return Just(opaque(svgColour(_coconut_case_name_1)))  #330 (line in Coconut source)
        if _coconut.isinstance(color, BrewerColor):  #331 (line in Coconut source)
            return Nothing()  #331 (line in Coconut source)


        raise _coconut.NotImplementedError  #320 (line in Coconut source)
else:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    @_coconut_match_params('1 color', {"color": 'Color', "return": 'Maybe[AlphaColour]'})  #320 (line in Coconut source)
    def toColour(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #320 (line in Coconut source)
        """
    toColour :: Color -> Maybe (AlphaColour Double)
    -- Nothing for the colors of palettes
    """  #320 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #320 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #320 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #320 (line in Coconut source)
        if not _coconut_match_check_3:  #326 (line in Coconut source)
            if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, RGB):  #326 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, RGB, 'RGB', 3)  #326 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #326 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_28[0]  #326 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_28[1]  #326 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_28[2]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_3 = True  #326 (line in Coconut source)
            if _coconut_match_check_3:  #326 (line in Coconut source)
                r = _coconut_match_set_name_r  #326 (line in Coconut source)
                g = _coconut_match_set_name_g  #326 (line in Coconut source)
                b = _coconut_match_set_name_b  #326 (line in Coconut source)

                return _coconut_tail_call_of(Just)(opaque(sRGB24(r, g, b)))  #326 (line in Coconut source)

        if not _coconut_match_check_3:  #327 (line in Coconut source)
            if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, RGBA):  #327 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, RGBA, 'RGBA', 4)  #327 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #327 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_30[0]  #327 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_30[1]  #327 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_30[2]  #327 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_30[3]  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_3 = True  #327 (line in Coconut source)
            if _coconut_match_check_3:  #327 (line in Coconut source)
                r = _coconut_match_set_name_r  #327 (line in Coconut source)
                g = _coconut_match_set_name_g  #327 (line in Coconut source)
                b = _coconut_match_set_name_b  #327 (line in Coconut source)
                a = _coconut_match_set_name_a  #327 (line in Coconut source)

                return _coconut_tail_call_of(Just)((withOpacity)(sRGB24(r, g, b), (a / 255)))  #327 (line in Coconut source)

        if not _coconut_match_check_3:  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, HSV):  #328 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, HSV, 'HSV', 3)  #328 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #328 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_32[0]  #328 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_32[1]  #328 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_32[2]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_3 = True  #328 (line in Coconut source)
            if _coconut_match_check_3:  #328 (line in Coconut source)
                h = _coconut_match_set_name_h  #328 (line in Coconut source)
                s = _coconut_match_set_name_s  #328 (line in Coconut source)
                v = _coconut_match_set_name_v  #328 (line in Coconut source)

                return _coconut_tail_call_of(Just)(opaque(sRGB(*T.cast(T.Any, hsv(h * 360, s, v)))))  #328 (line in Coconut source)

        if not _coconut_match_check_3:  #329 (line in Coconut source)
            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, X11Color):  #329 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_33, X11Color, 'X11Color', 1)  #329 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #329 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_34[0]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_3 = True  #329 (line in Coconut source)
            if _coconut_match_check_3:  #329 (line in Coconut source)
                name = _coconut_match_set_name_name  #329 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x11Colour(name))  #329 (line in Coconut source)

        if not _coconut_match_check_3:  #330 (line in Coconut source)
            if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, SVGColor):  #330 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_35, SVGColor, 'SVGColor', 1)  #330 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #330 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_36[0]  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_3 = True  #330 (line in Coconut source)
            if _coconut_match_check_3:  #330 (line in Coconut source)
                name = _coconut_match_set_name_name  #330 (line in Coconut source)

                return _coconut_tail_call_of(Just)(opaque(svgColour(name)))  #330 (line in Coconut source)

        if not _coconut_match_check_3:  #331 (line in Coconut source)
            if _coconut_match_args_len == 1:  #331 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, BrewerColor):  #331 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_37, BrewerColor, 'BrewerColor', 1)  #331 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_3 = True  #331 (line in Coconut source)
            if _coconut_match_check_3:  #331 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #331 (line in Coconut source)



        if _coconut_match_check_3 is False:  #320 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toColour', _coconut_match_args, _coconut_match_kwargs)  #320 (line in Coconut source)




def fromColour(colour: Colour) -> Color:  #334 (line in Coconut source)
    """
    fromColour :: Colour Double -> Color
    """  #337 (line in Coconut source)
    return RGB(*T.cast(T.Any, toSRGB24(colour)))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromColour)  #334 (line in Coconut source)


def fromAColour(colour: AlphaColour) -> Color:  #341 (line in Coconut source)
    """
    fromAColour :: AlphaColour Double -> Color
    """  #344 (line in Coconut source)
    _coconut_where_alpha_0 = alphaChannel(colour)  #351 (line in Coconut source)


    return X11Color(Transparent) if _coconut_where_alpha_0 == 0 else RGBA(  #345 (line in Coconut source)
        *T.cast(  #346 (line in Coconut source)
            T.Any,  #347 (line in Coconut source)
            (*toSRGB24(darken(1 / _coconut_where_alpha_0, (over)(colour, black))), round(_coconut_where_alpha_0 * 255))))  #348 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAColour)  #341 (line in Coconut source)


__all__ = [  #354 (line in Coconut source)
    "Color",  #355 (line in Coconut source)
    "RGB",  #356 (line in Coconut source)
    "RGBA",  #357 (line in Coconut source)
    "HSV",  #358 (line in Coconut source)
    "X11Color",  #359 (line in Coconut source)
    "SVGColor",  #360 (line in Coconut source)
    "BrewerColor",  #361 (line in Coconut source)
    "WC",  #362 (line in Coconut source)
    "WeightedColor",  #363 (line in Coconut source)
    "ColorList",  #364 (line in Coconut source)
    "toWC",  #365 (line in Coconut source)
    "toColorList",  #366 (line in Coconut source)
    "toColor",  #367 (line in Coconut source)
    "colorScheme",  #368 (line in Coconut source)
    "toWColor",  #369 (line in Coconut source)
    "toColour",  #370 (line in Coconut source)
    "fromColour",  #371 (line in Coconut source)
    "fromAColour"]  #372 (line in Coconut source)
