#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb28563f

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Diagrams/Backend/Rasterific/Text.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Backend.Rasterific.Text (the diagrams-rasterific package): text that
takes up room, since what draws it has the font.

    texterific("Hello") ||| circle(1)

Haskell's package comes with fonts, and this uses the system's: one with the
name that's given to Diagrams.TwoD.Text's font (which can be several, with
commas in between, or the path of a file), or else one that most systems have.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.io import unsafePerformIO  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.Data.Colour import black  #16 (line in Coconut source)
from prelude.Data.Monoid import Any  #17 (line in Coconut source)
from prelude.Diagrams.BoundingBox import BoundingBox  #18 (line in Coconut source)
from prelude.Diagrams.BoundingBox import contains  #18 (line in Coconut source)
from prelude.Diagrams.BoundingBox import fromCorners  #18 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import getEnvelope  #19 (line in Coconut source)
from prelude.Diagrams.Core.Query import Query  #20 (line in Coconut source)
from prelude.Diagrams.Core.Trace import getTrace  #21 (line in Coconut source)
from prelude.Diagrams.Core.Transform import identity  #22 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #23 (line in Coconut source)
from prelude.Diagrams.Core.Types import mkQD  #23 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import recommendFillColor  #24 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import BaselineText  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSlant  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSlantNormal  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeight  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightBold  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightBolder  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightHeavy  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightNormal  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightSemiBold  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightUltraBold  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import Text  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import fontSizeL  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import fontSlant  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import fontWeight  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Types import p2  #41 (line in Coconut source)
from prelude.Graphics.Text.TrueType import Font  #42 (line in Coconut source)
from prelude.Graphics.Text.TrueType import FontError  #42 (line in Coconut source)
from prelude.Graphics.Text.TrueType import FontStyle  #42 (line in Coconut source)
from prelude.Graphics.Text.TrueType import PointSize  #42 (line in Coconut source)
from prelude.Graphics.Text.TrueType import buildCache  #42 (line in Coconut source)
from prelude.Graphics.Text.TrueType import loadFontFile  #42 (line in Coconut source)
from prelude.Graphics.Text.TrueType import stringBoundingBox  #42 (line in Coconut source)

# What names that CSS has for any font of some kind can stand for
_generic = {  #53 (line in Coconut source)
    "sans-serif": (  #54 (line in Coconut source)
        "Open Sans",  #55 (line in Coconut source)
        "Helvetica",  #56 (line in Coconut source)
        "Arial",  #57 (line in Coconut source)
        "DejaVu Sans",  #58 (line in Coconut source)
        "Liberation Sans",  #59 (line in Coconut source)
        "Noto Sans",  #60 (line in Coconut source)
        "Segoe UI",  #61 (line in Coconut source)
        "Verdana",  #62 (line in Coconut source)
        "Roboto",  #63 (line in Coconut source)
        "Ubuntu", "FreeSans"),  #64 (line in Coconut source)
    "serif": (  #66 (line in Coconut source)
        "Times",  #67 (line in Coconut source)
        "Times New Roman",  #68 (line in Coconut source)
        "DejaVu Serif",  #69 (line in Coconut source)
        "Liberation Serif",  #70 (line in Coconut source)
        "Noto Serif",  #71 (line in Coconut source)
        "Georgia",  #72 (line in Coconut source)
        "FreeSerif"),  #73 (line in Coconut source)
    "monospace": (  #75 (line in Coconut source)
        "Menlo",  #76 (line in Coconut source)
        "Consolas",  #77 (line in Coconut source)
        "Courier New",  #78 (line in Coconut source)
        "DejaVu Sans Mono",  #79 (line in Coconut source)
        "Liberation Mono",  #80 (line in Coconut source)
        "Noto Sans Mono",  #81 (line in Coconut source)
        "FreeMono")}  #82 (line in Coconut source)

# (one inch has 72 points, so with this, a point is a unit)
_DPI = 72  #87 (line in Coconut source)


@memoize(None)  #90 (line in Coconut source)
@_coconut_lazy_annotated  #91 (line in Coconut source)
def _system_fonts() -> T.Mapping[(_coconut.typing.Tuple[str, FontStyle]), str]:  #91 (line in Coconut source)
    """The fonts that there are, by their names in lower case."""  #92 (line in Coconut source)
    fonts = unsafePerformIO(buildCache).fonts  #93 (line in Coconut source)
    return {  #94 (line in Coconut source)
        (kind.descriptorFamilyName.lower(), kind.descriptorStyle): path  #95 (line in Coconut source)
        for kind, path in fonts.items()}  #96 (line in Coconut source)



@memoize(None)  #100 (line in Coconut source)
@_coconut_tco  #101 (line in Coconut source)
@_coconut_lazy_annotated  #101 (line in Coconut source)
def _from_file(path: str) -> Font:  #101 (line in Coconut source)
    return _coconut_tail_call_of(_loaded)(path, unsafePerformIO(loadFontFile(path)))  #101 (line in Coconut source)



if TYPE_CHECKING:  #104 (line in Coconut source)
    def _loaded(path: str, font: Either[str, Font]) -> Font:  #104 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #104 (line in Coconut source)
            if _coconut.isinstance(font, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(font, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #104 (line in Coconut source)
                pass  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                _coconut.match_must_be_total(font)  #104 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        if _coconut.isinstance(font, Right):  #106 (line in Coconut source)
            _coconut_case_font_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(font))[0]  #106 (line in Coconut source)
            return _coconut_case_font_0  #106 (line in Coconut source)
        if _coconut.isinstance(font, Left):  #107 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Left)(font))[0]  #107 (line in Coconut source)
            raise FontError(f"{path}: {e}")  #108 (line in Coconut source)


        raise _coconut.NotImplementedError  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_match_params('2 path, font', {"path": 'str', "font": 'Either[str, Font]', "return": 'Font'})  #104 (line in Coconut source)
    def _loaded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 2:  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #106 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_font = _coconut_match_temp_1[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #106 (line in Coconut source)
                        _coconut_match_check_0 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                font = _coconut_match_set_name_font  #106 (line in Coconut source)

                return font  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #107 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_3[0]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #107 (line in Coconut source)
                        _coconut_match_check_0 = None  #107 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                path = _coconut_match_set_name_path  #107 (line in Coconut source)
                e = _coconut_match_set_name_e  #107 (line in Coconut source)

                raise FontError(f"{path}: {e}")  #108 (line in Coconut source)



        if not _coconut_match_check_0:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _loaded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #104 (line in Coconut source)




@memoize(None)  #111 (line in Coconut source)
@_coconut_tco  #112 (line in Coconut source)
@_coconut_lazy_annotated  #112 (line in Coconut source)
def _font_of(family: str, style: FontStyle) -> Font:  #112 (line in Coconut source)
    wanted = [name.strip(" '\"") for name in family.split(",")]  #113 (line in Coconut source)
    if wanted[0].lower().endswith((".ttf", ".ttc")):  #114 (line in Coconut source)
        return _coconut_tail_call_of(_from_file)(wanted[0])  #115 (line in Coconut source)
    names = [  #116 (line in Coconut source)
        other  #117 (line in Coconut source)
        for name in [*wanted, "sans-serif"]  #118 (line in Coconut source)
        for other in _generic.get(name.lower(), (name,))]  #119 (line in Coconut source)
    fonts = _system_fonts()  #121 (line in Coconut source)
    found = (  #122 (line in Coconut source)
        fonts[key]  #123 (line in Coconut source)
        for its_style in (style, FontStyle())  #124 (line in Coconut source)
        for name in names  #125 (line in Coconut source)
        for key in [(name.lower(), its_style),]  #126 (line in Coconut source)
        if key in fonts)  #127 (line in Coconut source)
    _coconut_case_match_to_0 = ((next(iter(fonts.values()), None) if (__coconut_none_coalesce_0__ := next(found, None)) is None else __coconut_none_coalesce_0__))  #129 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #130 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #130 (line in Coconut source)
        _coconut_case_match_check_0 = True  #130 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
        raise FontError(  #131 (line in Coconut source)
            "Diagrams.Backend.Rasterific: there are no TrueType fonts on this system")  #132 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
        if TYPE_CHECKING:  #134 (line in Coconut source)
            path = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
            assert _coconut_case_match_to_0 is not None  #134 (line in Coconut source)
        path = _coconut_case_match_to_0  #134 (line in Coconut source)
        return _coconut_tail_call_of(_from_file)(path)  #135 (line in Coconut source)



@_coconut_tco  #138 (line in Coconut source)
def fontNamed(family: str, slant: FontSlant, weight: FontWeight) -> Font:  #138 (line in Coconut source)
    """
    -- the system's font that's most like what was asked for, which raises an
    --  error if it doesn't have any
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(_font_of)(family, FontStyle(  #143 (line in Coconut source)
        (isinstance)(weight, (  #144 (line in Coconut source)
            FontWeightBold,  #145 (line in Coconut source)
            FontWeightBolder,  #146 (line in Coconut source)
            FontWeightSemiBold,  #147 (line in Coconut source)
            FontWeightUltraBold,  #148 (line in Coconut source)
            FontWeightHeavy)),  #149 (line in Coconut source)
        slant != FontSlantNormal()))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontNamed)  #138 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def fromFontStyle(slant: FontSlant, weight: FontWeight) -> Font:  #155 (line in Coconut source)
    """
    fromFontStyle :: FontSlant -> FontWeight -> Font
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(fontNamed)("sans-serif", slant, weight)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFontStyle)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def textBoundingBox(font: Font, size: float, s: str) -> BoundingBox:  #162 (line in Coconut source)
    """
    textBoundingBox :: RealFloat n => Font -> PointSize -> String -> BoundingBox V2 n
    -- of text whose baseline starts at the origin. The size is a number here,
    --  in the same units as the box
    """  #167 (line in Coconut source)
    box = stringBoundingBox(font, _DPI, PointSize(size), s)  #168 (line in Coconut source)
    return _coconut_tail_call_of(fromCorners)(p2((box.xMin, box.yMin)), p2((box.xMax, box.yMax)))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textBoundingBox)  #162 (line in Coconut source)


def textWidth(font: Font, size: float, s: str) -> float:  #172 (line in Coconut source)
    """
    -- how far from its start more text would go on
    """  #175 (line in Coconut source)
    return stringBoundingBox(font, _DPI, PointSize(size), s).xMax  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textWidth)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def texterific_(slant: FontSlant, weight: FontWeight, s: str) -> QDiagram:  #179 (line in Coconut source)
    """
    texterific' :: (TypeableFloat n, Renderable (Text n) b) => FontSlant -> FontWeight -> String -> QDiagram b V2 n Any
    """  #182 (line in Coconut source)
    box = textBoundingBox(fromFontStyle(slant, weight), 1, s)  #183 (line in Coconut source)
    return _coconut_tail_call_of((recommendFillColor))(black,  #184 (line in Coconut source)
        (fontSizeL)(1,  #193 (line in Coconut source)
        (fontWeight)(weight,  #192 (line in Coconut source)
        (fontSlant)(slant,  #191 (line in Coconut source)
        mkQD(  #185 (line in Coconut source)
            Text(identity, BaselineText(), s),  #186 (line in Coconut source)
            getEnvelope(box),  #187 (line in Coconut source)
            getTrace(box),  #188 (line in Coconut source)
            q=Query(lambda p: Any(contains(box, p))))))))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(texterific_)  #179 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def texterific(s: str) -> QDiagram:  #198 (line in Coconut source)
    """
    texterific :: (TypeableFloat n, Renderable (Text n) b) => String -> QDiagram b V2 n Any
    -- text of size 1, with an envelope around it, whose origin is at the start
    --  of its baseline. This can be scaled, but its style shouldn't be changed
    --  after, since that's what the envelope is for
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(texterific_)(FontSlantNormal(), FontWeightNormal(), s)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(texterific)  #198 (line in Coconut source)


__all__ = [  #208 (line in Coconut source)
    "texterific",  #209 (line in Coconut source)
    "texterific_",  #210 (line in Coconut source)
    "fromFontStyle",  #211 (line in Coconut source)
    "fontNamed",  #212 (line in Coconut source)
    "textBoundingBox",  #213 (line in Coconut source)
    "textWidth"]  #214 (line in Coconut source)
