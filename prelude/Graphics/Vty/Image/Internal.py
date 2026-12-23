#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe98a88c4

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Graphics/Vty/Image/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Image.Internal: what images are made of.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



from prelude.Graphics.Text.Width import safeWcwidth  #5 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #6 (line in Coconut source)


if TYPE_CHECKING:  #9 (line in Coconut source)
    @_coconut_tco  #9 (line in Coconut source)
    def _skip_columns(width: int, text: str, at: int) -> (_coconut.typing.Tuple[int, bool]):  #9 (line in Coconut source)
        """How many characters are in the first columns, and does the last one cross into the next?"""  #9 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    @_coconut_tco  #9 (line in Coconut source)
    @_coconut_match_params('0 width, text, at', {"width": 'int', "text": 'str', "at": 'int', "return": '(_coconut.typing.Tuple[int, bool])'})  #10 (line in Coconut source)
    def _skip_columns(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #9 (line in Coconut source)
        """How many characters are in the first columns, and does the last one cross into the next?"""  #9 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #9 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #9 (line in Coconut source)
        while True:  #9 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #9 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #9 (line in Coconut source)

            if TYPE_CHECKING:  #9 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #9 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #9 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #9 (line in Coconut source)
            if not _coconut_match_check_0:  #12 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #12 (line in Coconut source)
                if TYPE_CHECKING:  #12 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #12 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_sentinel  #12 (line in Coconut source)
                    text = _coconut_sentinel  #12 (line in Coconut source)
                    at = _coconut_sentinel  #12 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("at" in _coconut_match_kwargs)):  #12 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #12 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("at")  #12 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_0  #12 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_1  #12 (line in Coconut source)
                    if not _coconut_match_kwargs:  #12 (line in Coconut source)
                        _coconut_match_check_0 = True  #12 (line in Coconut source)
                if _coconut_match_check_0:  #12 (line in Coconut source)
                    text = _coconut_match_set_name_text  #12 (line in Coconut source)
                    at = _coconut_match_set_name_at  #12 (line in Coconut source)
                    if at >= len(text):  #12 (line in Coconut source)

                        return (at, False)  #12 (line in Coconut source)
                    else:  #12 (line in Coconut source)
                        _coconut_match_check_0 = False  #12 (line in Coconut source)

            if not _coconut_match_check_0:  #13 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #13 (line in Coconut source)
                if TYPE_CHECKING:  #13 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #13 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_sentinel  #13 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #13 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_sentinel  #13 (line in Coconut source)
                    width = _coconut_sentinel  #13 (line in Coconut source)
                    text = _coconut_sentinel  #13 (line in Coconut source)
                    at = _coconut_sentinel  #13 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("at" in _coconut_match_kwargs)):  #13 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("width")  #13 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #13 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("at")  #13 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_2  #13 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_3  #13 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_4  #13 (line in Coconut source)
                    if not _coconut_match_kwargs:  #13 (line in Coconut source)
                        _coconut_match_check_0 = True  #13 (line in Coconut source)
                if _coconut_match_check_0:  #13 (line in Coconut source)
                    width = _coconut_match_set_name_width  #13 (line in Coconut source)
                    text = _coconut_match_set_name_text  #13 (line in Coconut source)
                    at = _coconut_match_set_name_at  #13 (line in Coconut source)

                    w = safeWcwidth(text[at])  #14 (line in Coconut source)
                    if width < w:  #15 (line in Coconut source)
                        return (at, width != 0)  #15 (line in Coconut source)
                    try:  #15 (line in Coconut source)
                        _coconut_tre_check_0 = _skip_columns is _coconut_recursive_func_0  #15 (line in Coconut source)
                    except _coconut.NameError:  #15 (line in Coconut source)
                        _coconut_tre_check_0 = False  #15 (line in Coconut source)
                    if _coconut_tre_check_0:  #15 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(width - w, text, at + 1)  #15 (line in Coconut source)
                        continue  #15 (line in Coconut source)
                    else:  #15 (line in Coconut source)
                        return _coconut_tail_call_of(_skip_columns)(width - w, text, at + 1)  #15 (line in Coconut source)




            if _coconut_match_check_0 is False:  #9 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _skip_columns:', _coconut_match_args, _coconut_match_kwargs)  #9 (line in Coconut source)
            return None  #9 (line in Coconut source)

    _coconut_recursive_func_0 = _skip_columns  #9 (line in Coconut source)



def clipText(text: str, left: int, width: int) -> str:  #18 (line in Coconut source)
    """
    clipText :: Text -> Int -> Int -> Text
    -- without the columns to the left, and only as wide as this; half of a
    --  wide character is a "…"
    """  #23 (line in Coconut source)
    if text.isascii() and text.isprintable():  #24 (line in Coconut source)
        return text[left:left + width]  #25 (line in Coconut source)
    start, half = _skip_columns(left, text, 0)  #26 (line in Coconut source)
    rest = "…" + text[start + 1:] if half else text[start:]  #27 (line in Coconut source)
    end, cut = _skip_columns(width, rest, 0)  #28 (line in Coconut source)
    return rest[:end] + ("…" if cut else "")  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipText)  #18 (line in Coconut source)


class _coconut_union_Image(_coconut.union_base):  #32 (line in Coconut source)
    """
    data Image -- a rectangle of text, which can have holes
    instance Monoid Image -- (<>) puts one above another, and (<|>) beside
    """  #36 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HorizText], _coconut.typing.Type[HorizJoin], _coconut.typing.Type[VertJoin], _coconut.typing.Type[BGFill], _coconut.typing.Type[Crop], _coconut.typing.Type[EmptyImage]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Image]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('HorizText', 'HorizJoin', 'VertJoin', 'BGFill', 'Crop', 'EmptyImage')  #32 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def __alt__(self: Image, other: Image) -> Image:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
        return _coconut_tail_call_of(horizJoin)(self, other)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __mappend__(self: Image, other: Image) -> Image:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
        return _coconut_tail_call_of(vertJoin)(self, other)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __add__(self: Image, other: Image) -> Image:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)
        return _coconut_tail_call_of(vertJoin)(self, other)  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __mempty__() -> Image:  #51 (line in Coconut source)
        return EmptyImage()  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #32 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Image'))(_coconut_union_Image)  #32 (line in Coconut source)
class HorizText(_coconut_union_Image, _coconut.typing.NamedTuple("HorizText", [("attr", 'Attr'), ("displayText", 'str'), ("outputWidth", 'int'), ("charWidth", 'int')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('attr', 'displayText', 'outputWidth', 'charWidth')  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        attr: Attr  #37 (line in Coconut source)
        displayText: str  #37 (line in Coconut source)
        outputWidth: int  #37 (line in Coconut source)
        charWidth: int  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attr, displayText, outputWidth, charWidth,) = _coconut.data_field_getters(4)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attr', 'displayText', 'outputWidth', 'charWidth'))  #37 (line in Coconut source)
class HorizJoin(_coconut_union_Image, _coconut.typing.NamedTuple("HorizJoin", [("partLeft", 'Image'), ("partRight", 'Image'), ("outputWidth", 'int'), ("outputHeight", 'int')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('partLeft', 'partRight', 'outputWidth', 'outputHeight')  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        partLeft: Image  #38 (line in Coconut source)
        partRight: Image  #38 (line in Coconut source)
        outputWidth: int  #38 (line in Coconut source)
        outputHeight: int  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (partLeft, partRight, outputWidth, outputHeight,) = _coconut.data_field_getters(4)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('partLeft', 'partRight', 'outputWidth', 'outputHeight'))  #38 (line in Coconut source)
class VertJoin(_coconut_union_Image, _coconut.typing.NamedTuple("VertJoin", [("partTop", 'Image'), ("partBottom", 'Image'), ("outputWidth", 'int'), ("outputHeight", 'int')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('partTop', 'partBottom', 'outputWidth', 'outputHeight')  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        partTop: Image  #39 (line in Coconut source)
        partBottom: Image  #39 (line in Coconut source)
        outputWidth: int  #39 (line in Coconut source)
        outputHeight: int  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (partTop, partBottom, outputWidth, outputHeight,) = _coconut.data_field_getters(4)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('partTop', 'partBottom', 'outputWidth', 'outputHeight'))  #39 (line in Coconut source)
class BGFill(_coconut_union_Image, _coconut.typing.NamedTuple("BGFill", [("outputWidth", 'int'), ("outputHeight", 'int')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('outputWidth', 'outputHeight')  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        outputWidth: int  #40 (line in Coconut source)
        outputHeight: int  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outputWidth, outputHeight,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outputWidth', 'outputHeight'))  #40 (line in Coconut source)
class Crop(_coconut_union_Image, _coconut.typing.NamedTuple("Crop", [("croppedImage", 'Image'), ("leftSkip", 'int'), ("topSkip", 'int'), ("outputWidth", 'int'), ("outputHeight", 'int')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('croppedImage', 'leftSkip', 'topSkip', 'outputWidth', 'outputHeight')  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        croppedImage: Image  #41 (line in Coconut source)
        leftSkip: int  #41 (line in Coconut source)
        topSkip: int  #41 (line in Coconut source)
        outputWidth: int  #41 (line in Coconut source)
        outputHeight: int  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (croppedImage, leftSkip, topSkip, outputWidth, outputHeight,) = _coconut.data_field_getters(5)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('croppedImage', 'leftSkip', 'topSkip', 'outputWidth', 'outputHeight'))  #41 (line in Coconut source)
class EmptyImage(_coconut_union_Image, _coconut.collections.namedtuple("EmptyImage", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    Image = HorizText | HorizJoin | VertJoin | BGFill | Crop | EmptyImage  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_Image.__union_variants__ = (HorizText, HorizJoin, VertJoin, BGFill, Crop, EmptyImage)  #32 (line in Coconut source)
    _coconut_union_Image.__union__ = _coconut_union_Image  #32 (line in Coconut source)
    Image = _coconut_union_Image  #32 (line in Coconut source)

if TYPE_CHECKING:  #54 (line in Coconut source)
    def imageWidth(image: Image) -> int:  #54 (line in Coconut source)
        """imageWidth :: Image -> Int"""  #54 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    @_coconut_match_params('0 image', {"image": 'Image', "return": 'int'})  #54 (line in Coconut source)
    def imageWidth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """imageWidth :: Image -> Int"""  #54 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #54 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        if not _coconut_match_check_1:  #57 (line in Coconut source)
            if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, EmptyImage):  #57 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is EmptyImage and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, EmptyImage, 'EmptyImage', 0)  #57 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)

                return 0  #57 (line in Coconut source)

        if not _coconut_match_check_1:  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_sentinel  #58 (line in Coconut source)
                image = _coconut_sentinel  #58 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("image" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("image")  #58 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_7  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_1 = True  #58 (line in Coconut source)
            if _coconut_match_check_1:  #58 (line in Coconut source)
                image = _coconut_match_set_name_image  #58 (line in Coconut source)

                return image.outputWidth  #58 (line in Coconut source)



        if _coconut_match_check_1 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def imageWidth:', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




if TYPE_CHECKING:  #61 (line in Coconut source)
    def imageHeight(image: Image) -> int:  #61 (line in Coconut source)
        """imageHeight :: Image -> Int"""  #61 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    @_coconut_match_params('0 image', {"image": 'Image', "return": 'int'})  #61 (line in Coconut source)
    def imageHeight(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
        """imageHeight :: Image -> Int"""  #61 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #61 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        if not _coconut_match_check_2:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, EmptyImage):  #64 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is EmptyImage and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, EmptyImage, 'EmptyImage', 0)  #64 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_2 = True  #64 (line in Coconut source)
            if _coconut_match_check_2:  #64 (line in Coconut source)

                return 0  #64 (line in Coconut source)

        if not _coconut_match_check_2:  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, HorizText):  #65 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is HorizText and _coconut.len(_coconut_match_temp_10) == 4 else _coconut_match_data_fields(_coconut_match_temp_10, HorizText, 'HorizText', 4)  #65 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_2 = True  #65 (line in Coconut source)
            if _coconut_match_check_2:  #65 (line in Coconut source)

                return 1  #65 (line in Coconut source)

        if not _coconut_match_check_2:  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_sentinel  #66 (line in Coconut source)
                image = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("image" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("image")  #66 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_12  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_2 = True  #66 (line in Coconut source)
            if _coconut_match_check_2:  #66 (line in Coconut source)
                image = _coconut_match_set_name_image  #66 (line in Coconut source)

                return image.outputHeight  #66 (line in Coconut source)



        if _coconut_match_check_2 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def imageHeight:', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    def horizJoin(left: Image, right: Image) -> Image:  #69 (line in Coconut source)
        """
    horizJoin :: Image -> Image -> Image
    -- side by side; under the shorter of them is a hole
    """  #69 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_match_params('0 left, right', {"left": 'Image', "right": 'Image', "return": 'Image'})  #69 (line in Coconut source)
    def horizJoin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    horizJoin :: Image -> Image -> Image
    -- side by side; under the shorter of them is a hole
    """  #69 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #69 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
        if not _coconut_match_check_3:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #75 (line in Coconut source)
                right = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("right" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("right")  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, EmptyImage):  #75 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is EmptyImage and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, EmptyImage, 'EmptyImage', 0)  #75 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_14  #75 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_3 = True  #75 (line in Coconut source)
            if _coconut_match_check_3:  #75 (line in Coconut source)
                right = _coconut_match_set_name_right  #75 (line in Coconut source)

                return right  #75 (line in Coconut source)

        if not _coconut_match_check_3:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #76 (line in Coconut source)
                left = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, EmptyImage):  #76 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is EmptyImage and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, EmptyImage, 'EmptyImage', 0)  #76 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_3 = True  #76 (line in Coconut source)
            if _coconut_match_check_3:  #76 (line in Coconut source)
                left = _coconut_match_set_name_left  #76 (line in Coconut source)

                return left  #76 (line in Coconut source)

        if not _coconut_match_check_3:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_w1 = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_c1 = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_w2 = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_c2 = _coconut_sentinel  #77 (line in Coconut source)
                attr = _coconut_sentinel  #77 (line in Coconut source)
                t1 = _coconut_sentinel  #77 (line in Coconut source)
                w1 = _coconut_sentinel  #77 (line in Coconut source)
                c1 = _coconut_sentinel  #77 (line in Coconut source)
                t2 = _coconut_sentinel  #77 (line in Coconut source)
                w2 = _coconut_sentinel  #77 (line in Coconut source)
                c2 = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 2:  #77 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #77 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, HorizText)) and (_coconut.isinstance(_coconut_match_temp_19, HorizText)):  #77 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is HorizText and _coconut.len(_coconut_match_temp_18) == 4 else _coconut_match_data_fields(_coconut_match_temp_18, HorizText, 'HorizText', 4)  #77 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is HorizText and _coconut.len(_coconut_match_temp_19) == 4 else _coconut_match_data_fields(_coconut_match_temp_19, HorizText, 'HorizText', 4)  #77 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #77 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_20[0]  #77 (line in Coconut source)
                        _coconut_match_set_name_t1 = _coconut_match_temp_20[1]  #77 (line in Coconut source)
                        _coconut_match_set_name_w1 = _coconut_match_temp_20[2]  #77 (line in Coconut source)
                        _coconut_match_set_name_c1 = _coconut_match_temp_20[3]  #77 (line in Coconut source)
                        attr = _coconut_match_set_name_attr  #77 (line in Coconut source)
                        _coconut_match_set_name_t2 = _coconut_match_temp_21[1]  #77 (line in Coconut source)
                        _coconut_match_set_name_w2 = _coconut_match_temp_21[2]  #77 (line in Coconut source)
                        _coconut_match_set_name_c2 = _coconut_match_temp_21[3]  #77 (line in Coconut source)
                        if _coconut_match_temp_21[0] == attr:  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_3 = True  #77 (line in Coconut source)
            if _coconut_match_check_3:  #77 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #77 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #77 (line in Coconut source)
                w1 = _coconut_match_set_name_w1  #77 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #77 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #77 (line in Coconut source)
                w2 = _coconut_match_set_name_w2  #77 (line in Coconut source)
                c2 = _coconut_match_set_name_c2  #77 (line in Coconut source)

                return HorizText(attr, t1 + t2, w1 + w2, c1 + c2)  #77 (line in Coconut source)

        if not _coconut_match_check_3:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #78 (line in Coconut source)
                left = _coconut_sentinel  #78 (line in Coconut source)
                right = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("right" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("left")  #78 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("right")  #78 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_22  #78 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_23  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_3 = True  #78 (line in Coconut source)
            if _coconut_match_check_3:  #78 (line in Coconut source)
                left = _coconut_match_set_name_left  #78 (line in Coconut source)
                right = _coconut_match_set_name_right  #78 (line in Coconut source)

                height = max(imageHeight(left), imageHeight(right))  #79 (line in Coconut source)
                return HorizJoin(  #80 (line in Coconut source)
                    _to_height(height, left), _to_height(height, right), imageWidth(left) + imageWidth(right), height)  #81 (line in Coconut source)



        if _coconut_match_check_3 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def horizJoin:', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




if TYPE_CHECKING:  #85 (line in Coconut source)
    def vertJoin(top: Image, bottom: Image) -> Image:  #85 (line in Coconut source)
        """
    vertJoin :: Image -> Image -> Image
    -- one above the other; to the right of the narrower of them is a hole
    """  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_match_params('0 top, bottom', {"top": 'Image', "bottom": 'Image', "return": 'Image'})  #85 (line in Coconut source)
    def vertJoin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    vertJoin :: Image -> Image -> Image
    -- one above the other; to the right of the narrower of them is a hole
    """  #85 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        if TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #85 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
        if not _coconut_match_check_4:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_set_name_bottom = _coconut_sentinel  #91 (line in Coconut source)
                bottom = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("bottom" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bottom")  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, EmptyImage):  #91 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is EmptyImage and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, EmptyImage, 'EmptyImage', 0)  #91 (line in Coconut source)
                    _coconut_match_set_name_bottom = _coconut_match_temp_25  #91 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_4 = True  #91 (line in Coconut source)
            if _coconut_match_check_4:  #91 (line in Coconut source)
                bottom = _coconut_match_set_name_bottom  #91 (line in Coconut source)

                return bottom  #91 (line in Coconut source)

        if not _coconut_match_check_4:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_sentinel  #92 (line in Coconut source)
                top = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("top" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, EmptyImage):  #92 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is EmptyImage and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, EmptyImage, 'EmptyImage', 0)  #92 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_4 = True  #92 (line in Coconut source)
            if _coconut_match_check_4:  #92 (line in Coconut source)
                top = _coconut_match_set_name_top  #92 (line in Coconut source)

                return top  #92 (line in Coconut source)

        if not _coconut_match_check_4:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_sentinel  #93 (line in Coconut source)
                _coconut_match_set_name_bottom = _coconut_sentinel  #93 (line in Coconut source)
                top = _coconut_sentinel  #93 (line in Coconut source)
                bottom = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bottom" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("top")  #93 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bottom")  #93 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_temp_29  #93 (line in Coconut source)
                _coconut_match_set_name_bottom = _coconut_match_temp_30  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_4 = True  #93 (line in Coconut source)
            if _coconut_match_check_4:  #93 (line in Coconut source)
                top = _coconut_match_set_name_top  #93 (line in Coconut source)
                bottom = _coconut_match_set_name_bottom  #93 (line in Coconut source)

                width = max(imageWidth(top), imageWidth(bottom))  #94 (line in Coconut source)
                return VertJoin(  #95 (line in Coconut source)
                    _to_width(width, top), _to_width(width, bottom), width, imageHeight(top) + imageHeight(bottom))  #96 (line in Coconut source)



        if _coconut_match_check_4 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def vertJoin:', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




def _to_height(height: int, image: Image) -> Image:  #100 (line in Coconut source)
    _coconut_where_missing_0 = height - imageHeight(image)  #102 (line in Coconut source)
    _coconut_where_width_0 = imageWidth(image)  #103 (line in Coconut source)


    return image if _coconut_where_missing_0 <= 0 else VertJoin(image, BGFill(_coconut_where_width_0, _coconut_where_missing_0), _coconut_where_width_0, height)  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_height)  #100 (line in Coconut source)


def _to_width(width: int, image: Image) -> Image:  #106 (line in Coconut source)
    _coconut_where_missing_1 = width - imageWidth(image)  #108 (line in Coconut source)
    _coconut_where_height_0 = imageHeight(image)  #109 (line in Coconut source)


    return image if _coconut_where_missing_1 <= 0 else HorizJoin(image, BGFill(_coconut_where_missing_1, _coconut_where_height_0), width, _coconut_where_height_0)  #107 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_width)  #106 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    def rewriteAttrs(func: _coconut.typing.Callable[[Attr], Attr], image: Image) -> Image:  #112 (line in Coconut source)
        """rewriteAttrs :: (Attr -> Attr) -> Image -> Image"""  #112 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_match_params('0 func, image', {"func": '_coconut.typing.Callable[[Attr], Attr]', "image": 'Image', "return": 'Image'})  #112 (line in Coconut source)
    def rewriteAttrs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """rewriteAttrs :: (Attr -> Attr) -> Image -> Image"""  #112 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #112 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_5:  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #115 (line in Coconut source)
                func = _coconut_sentinel  #115 (line in Coconut source)
                attr = _coconut_sentinel  #115 (line in Coconut source)
                text = _coconut_sentinel  #115 (line in Coconut source)
                w = _coconut_sentinel  #115 (line in Coconut source)
                c = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, HorizText):  #115 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is HorizText and _coconut.len(_coconut_match_temp_31) == 4 else _coconut_match_data_fields(_coconut_match_temp_31, HorizText, 'HorizText', 4)  #115 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_32[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_32[1]  #115 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_32[2]  #115 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_32[3]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_5 = True  #115 (line in Coconut source)
            if _coconut_match_check_5:  #115 (line in Coconut source)
                func = _coconut_match_set_name_func  #115 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #115 (line in Coconut source)
                text = _coconut_match_set_name_text  #115 (line in Coconut source)
                w = _coconut_match_set_name_w  #115 (line in Coconut source)
                c = _coconut_match_set_name_c  #115 (line in Coconut source)

                return HorizText(func(attr), text, w, c)  #115 (line in Coconut source)

        if not _coconut_match_check_5:  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #116 (line in Coconut source)
                func = _coconut_sentinel  #116 (line in Coconut source)
                l = _coconut_sentinel  #116 (line in Coconut source)
                r = _coconut_sentinel  #116 (line in Coconut source)
                w = _coconut_sentinel  #116 (line in Coconut source)
                h = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, HorizJoin):  #116 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is HorizJoin and _coconut.len(_coconut_match_temp_33) == 4 else _coconut_match_data_fields(_coconut_match_temp_33, HorizJoin, 'HorizJoin', 4)  #116 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_34[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_34[1]  #116 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_34[2]  #116 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_34[3]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_5 = True  #116 (line in Coconut source)
            if _coconut_match_check_5:  #116 (line in Coconut source)
                func = _coconut_match_set_name_func  #116 (line in Coconut source)
                l = _coconut_match_set_name_l  #116 (line in Coconut source)
                r = _coconut_match_set_name_r  #116 (line in Coconut source)
                w = _coconut_match_set_name_w  #116 (line in Coconut source)
                h = _coconut_match_set_name_h  #116 (line in Coconut source)

                return HorizJoin(rewriteAttrs(func, l), rewriteAttrs(func, r), w, h)  #116 (line in Coconut source)

        if not _coconut_match_check_5:  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #117 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #117 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #117 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #117 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #117 (line in Coconut source)
                func = _coconut_sentinel  #117 (line in Coconut source)
                t = _coconut_sentinel  #117 (line in Coconut source)
                b = _coconut_sentinel  #117 (line in Coconut source)
                w = _coconut_sentinel  #117 (line in Coconut source)
                h = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, VertJoin):  #117 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is VertJoin and _coconut.len(_coconut_match_temp_35) == 4 else _coconut_match_data_fields(_coconut_match_temp_35, VertJoin, 'VertJoin', 4)  #117 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_36[0]  #117 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_36[1]  #117 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_36[2]  #117 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_36[3]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_5 = True  #117 (line in Coconut source)
            if _coconut_match_check_5:  #117 (line in Coconut source)
                func = _coconut_match_set_name_func  #117 (line in Coconut source)
                t = _coconut_match_set_name_t  #117 (line in Coconut source)
                b = _coconut_match_set_name_b  #117 (line in Coconut source)
                w = _coconut_match_set_name_w  #117 (line in Coconut source)
                h = _coconut_match_set_name_h  #117 (line in Coconut source)

                return VertJoin(rewriteAttrs(func, t), rewriteAttrs(func, b), w, h)  #117 (line in Coconut source)

        if not _coconut_match_check_5:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #118 (line in Coconut source)
                func = _coconut_sentinel  #118 (line in Coconut source)
                inside = _coconut_sentinel  #118 (line in Coconut source)
                l = _coconut_sentinel  #118 (line in Coconut source)
                t = _coconut_sentinel  #118 (line in Coconut source)
                w = _coconut_sentinel  #118 (line in Coconut source)
                h = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Crop):  #118 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Crop and _coconut.len(_coconut_match_temp_37) == 5 else _coconut_match_data_fields(_coconut_match_temp_37, Crop, 'Crop', 5)  #118 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_38[0]  #118 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_38[1]  #118 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_38[2]  #118 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_38[3]  #118 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_38[4]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_5 = True  #118 (line in Coconut source)
            if _coconut_match_check_5:  #118 (line in Coconut source)
                func = _coconut_match_set_name_func  #118 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #118 (line in Coconut source)
                l = _coconut_match_set_name_l  #118 (line in Coconut source)
                t = _coconut_match_set_name_t  #118 (line in Coconut source)
                w = _coconut_match_set_name_w  #118 (line in Coconut source)
                h = _coconut_match_set_name_h  #118 (line in Coconut source)

                return Crop(rewriteAttrs(func, inside), l, t, w, h)  #118 (line in Coconut source)

        if not _coconut_match_check_5:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_sentinel  #119 (line in Coconut source)
                image = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #119 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_39  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_5 = True  #119 (line in Coconut source)
            if _coconut_match_check_5:  #119 (line in Coconut source)
                image = _coconut_match_set_name_image  #119 (line in Coconut source)

                return image  #119 (line in Coconut source)



        if _coconut_match_check_5 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rewriteAttrs:', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




@_coconut_tco  #122 (line in Coconut source)
def ppImageStructure(image: Image) -> str:  #122 (line in Coconut source)
    """ppImageStructure :: Image -> String -- how it was put together, for debugging"""  #123 (line in Coconut source)
    return _coconut_tail_call_of(_structure)(0, image)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppImageStructure)  #122 (line in Coconut source)


def _structure(depth: int, image: Image) -> str:  #127 (line in Coconut source)
    _coconut_where_shown_0, _coconut_where_parts_0 = _parts(image)  #128 (line in Coconut source)


    return "  " * depth + "\n".join([_coconut_where_shown_0, *map(_coconut_partial(_structure, depth + 1), _coconut_where_parts_0)])  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_structure)  #127 (line in Coconut source)


if TYPE_CHECKING:  #131 (line in Coconut source)
    def _parts(image: Image) -> (_coconut.typing.Tuple[str, _coconut.typing.Sequence[Image]]):  #131 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #131 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(image: Image) -> None:  #131 (line in Coconut source)
        if _coconut.isinstance(image, HorizText) or _coconut.isinstance(image, BGFill) or _coconut.isinstance(image, HorizJoin) or _coconut.isinstance(image, VertJoin) or _coconut.isinstance(image, Crop) or _coconut.isinstance(image, EmptyImage):  #131 (line in Coconut source)
            pass  #131 (line in Coconut source)
        else:  #131 (line in Coconut source)
            _coconut.match_must_be_total(image)  #131 (line in Coconut source)

else:  #131 (line in Coconut source)
    @_coconut_match_params('1 image', {"image": 'Image', "return": '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Image]])'})  #131 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        if TYPE_CHECKING:  #131 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #131 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        if not _coconut_match_check_6:  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #133 (line in Coconut source)
                w = _coconut_sentinel  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, HorizText):  #133 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is HorizText and _coconut.len(_coconut_match_temp_40) == 4 else _coconut_match_data_fields(_coconut_match_temp_40, HorizText, 'HorizText', 4)  #133 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_41[2]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_6 = True  #133 (line in Coconut source)
            if _coconut_match_check_6:  #133 (line in Coconut source)
                w = _coconut_match_set_name_w  #133 (line in Coconut source)

                return (f"HorizText({w})", ())  #133 (line in Coconut source)

        if not _coconut_match_check_6:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #134 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #134 (line in Coconut source)
                w = _coconut_sentinel  #134 (line in Coconut source)
                h = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, BGFill):  #134 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is BGFill and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, BGFill, 'BGFill', 2)  #134 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_43[0]  #134 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_43[1]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_6 = True  #134 (line in Coconut source)
            if _coconut_match_check_6:  #134 (line in Coconut source)
                w = _coconut_match_set_name_w  #134 (line in Coconut source)
                h = _coconut_match_set_name_h  #134 (line in Coconut source)

                return (f"BGFill({w},{h})", ())  #134 (line in Coconut source)

        if not _coconut_match_check_6:  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #135 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #135 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #135 (line in Coconut source)
                l = _coconut_sentinel  #135 (line in Coconut source)
                r = _coconut_sentinel  #135 (line in Coconut source)
                w = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, HorizJoin):  #135 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is HorizJoin and _coconut.len(_coconut_match_temp_44) == 4 else _coconut_match_data_fields(_coconut_match_temp_44, HorizJoin, 'HorizJoin', 4)  #135 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_45[0]  #135 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_45[1]  #135 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_45[2]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_6 = True  #135 (line in Coconut source)
            if _coconut_match_check_6:  #135 (line in Coconut source)
                l = _coconut_match_set_name_l  #135 (line in Coconut source)
                r = _coconut_match_set_name_r  #135 (line in Coconut source)
                w = _coconut_match_set_name_w  #135 (line in Coconut source)

                return (f"HorizJoin({w})", (l, r))  #135 (line in Coconut source)

        if not _coconut_match_check_6:  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #136 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #136 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #136 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #136 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #136 (line in Coconut source)
                t = _coconut_sentinel  #136 (line in Coconut source)
                b = _coconut_sentinel  #136 (line in Coconut source)
                w = _coconut_sentinel  #136 (line in Coconut source)
                h = _coconut_sentinel  #136 (line in Coconut source)
            if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, VertJoin):  #136 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is VertJoin and _coconut.len(_coconut_match_temp_46) == 4 else _coconut_match_data_fields(_coconut_match_temp_46, VertJoin, 'VertJoin', 4)  #136 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_47[0]  #136 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_47[1]  #136 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_47[2]  #136 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_47[3]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_6 = True  #136 (line in Coconut source)
            if _coconut_match_check_6:  #136 (line in Coconut source)
                t = _coconut_match_set_name_t  #136 (line in Coconut source)
                b = _coconut_match_set_name_b  #136 (line in Coconut source)
                w = _coconut_match_set_name_w  #136 (line in Coconut source)
                h = _coconut_match_set_name_h  #136 (line in Coconut source)

                return (f"VertJoin({w}, {h})", (t, b))  #136 (line in Coconut source)

        if not _coconut_match_check_6:  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_sentinel  #137 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #137 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #137 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #137 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #137 (line in Coconut source)
                inside = _coconut_sentinel  #137 (line in Coconut source)
                l = _coconut_sentinel  #137 (line in Coconut source)
                t = _coconut_sentinel  #137 (line in Coconut source)
                w = _coconut_sentinel  #137 (line in Coconut source)
                h = _coconut_sentinel  #137 (line in Coconut source)
            if _coconut_match_args_len == 1:  #137 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Crop):  #137 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Crop and _coconut.len(_coconut_match_temp_48) == 5 else _coconut_match_data_fields(_coconut_match_temp_48, Crop, 'Crop', 5)  #137 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #137 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_49[0]  #137 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_49[1]  #137 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_49[2]  #137 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_49[3]  #137 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_49[4]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_6 = True  #137 (line in Coconut source)
            if _coconut_match_check_6:  #137 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #137 (line in Coconut source)
                l = _coconut_match_set_name_l  #137 (line in Coconut source)
                t = _coconut_match_set_name_t  #137 (line in Coconut source)
                w = _coconut_match_set_name_w  #137 (line in Coconut source)
                h = _coconut_match_set_name_h  #137 (line in Coconut source)

                return (f"Crop({l},{t},{w},{h})", (inside,))  #137 (line in Coconut source)

        if not _coconut_match_check_6:  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
            if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, EmptyImage):  #138 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is EmptyImage and _coconut.len(_coconut_match_temp_50) == 0 else _coconut_match_data_fields(_coconut_match_temp_50, EmptyImage, 'EmptyImage', 0)  #138 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_6 = True  #138 (line in Coconut source)
            if _coconut_match_check_6:  #138 (line in Coconut source)

                return ("EmptyImage", ())  #138 (line in Coconut source)



        if _coconut_match_check_6 is False:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)




__all__ = [  #141 (line in Coconut source)
    "clipText",  #142 (line in Coconut source)
    "Image",  #143 (line in Coconut source)
    "imageWidth",  #144 (line in Coconut source)
    "imageHeight",  #145 (line in Coconut source)
    "horizJoin",  #146 (line in Coconut source)
    "vertJoin",  #147 (line in Coconut source)
    "rewriteAttrs",  #148 (line in Coconut source)
    "ppImageStructure",  #149 (line in Coconut source)
    "HorizText",  #150 (line in Coconut source)
    "HorizJoin",  #151 (line in Coconut source)
    "VertJoin",  #152 (line in Coconut source)
    "BGFill",  #153 (line in Coconut source)
    "Crop",  #154 (line in Coconut source)
    "EmptyImage"]  #155 (line in Coconut source)
