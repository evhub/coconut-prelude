#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x34389bfd

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Graphics/Vty/Image/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Image.Internal: what images are made of.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.Graphics.Text.Width import safeWcwidth  #5 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #6 (line in Coconut source)


if TYPE_CHECKING:  #9 (line in Coconut source)
    @_coconut_tco  #9 (line in Coconut source)
    def _skip_columns(width: int, text: str, at: int) -> (_coconut.typing.Tuple[int, bool]):  #9 (line in Coconut source)
        """How many characters are in the first columns, and does the last one cross into the next?"""  #9 (line in Coconut source)

        if at >= len(text):  #12 (line in Coconut source)
            return (at, False)  #12 (line in Coconut source)
        w = safeWcwidth(text[at])  #14 (line in Coconut source)
        return (at, width != 0) if width < w else _skip_columns(width - w, text, at + 1)  #15 (line in Coconut source)


else:  #9 (line in Coconut source)
    @_coconut_tco  #9 (line in Coconut source)
    @_coconut_match_params('0 width, text, at', {"width": 'int', "text": 'str', "at": 'int', "return": '(_coconut.typing.Tuple[int, bool])'})  #9 (line in Coconut source)
    def _skip_columns(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #9 (line in Coconut source)
        """How many characters are in the first columns, and does the last one cross into the next?"""  #9 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #9 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #9 (line in Coconut source)
        while True:  #9 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #9 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #9 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #9 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #9 (line in Coconut source)
            if not _coconut_match_check_0:  #12 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #12 (line in Coconut source)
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
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #15 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(width - w, text, at + 1)  #15 (line in Coconut source)
                        continue  #15 (line in Coconut source)
                    else:  #15 (line in Coconut source)
                        return _coconut_tail_call_of(_skip_columns)(width - w, text, at + 1)  #15 (line in Coconut source)




            if _coconut_match_check_0 is False:  #9 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _skip_columns', _coconut_match_args, _coconut_match_kwargs)  #9 (line in Coconut source)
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

    @_coconut_tco  #59 (line in Coconut source)
    def __alt__(self: Image, other: Image) -> Image:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
        return _coconut_tail_call_of(horizJoin)(self, other)  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __mappend__(self: Image, other: Image) -> Image:  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
        return _coconut_tail_call_of(vertJoin)(self, other)  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __add__(self: Image, other: Image) -> Image:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
        return _coconut_tail_call_of(vertJoin)(self, other)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __mempty__() -> Image:  #66 (line in Coconut source)
        return EmptyImage()  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #32 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Image = _coconut.class_named(_coconut_py_str('Image'))(_coconut_union_Image)  #32 (line in Coconut source)
class HorizText(_coconut_union_Image, _coconut.NamedTuple("HorizText", [("attr", 'Attr'), ("displayText", 'str'), ("outputWidth", 'int'), ("charWidth", 'int')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('attr', 'displayText', 'outputWidth', 'charWidth')  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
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

class HorizJoin(_coconut_union_Image, _coconut.NamedTuple("HorizJoin", [("partLeft", 'Image'), ("partRight", 'Image'), ("outputWidth", 'int'), ("outputHeight", 'int')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('partLeft', 'partRight', 'outputWidth', 'outputHeight')  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        partLeft: Image  #39 (line in Coconut source)
        partRight: Image  #39 (line in Coconut source)
        outputWidth: int  #39 (line in Coconut source)
        outputHeight: int  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (partLeft, partRight, outputWidth, outputHeight,) = _coconut.data_field_getters(4)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('partLeft', 'partRight', 'outputWidth', 'outputHeight'))  #39 (line in Coconut source)

class VertJoin(_coconut_union_Image, _coconut.NamedTuple("VertJoin", [("partTop", 'Image'), ("partBottom", 'Image'), ("outputWidth", 'int'), ("outputHeight", 'int')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('partTop', 'partBottom', 'outputWidth', 'outputHeight')  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        partTop: Image  #46 (line in Coconut source)
        partBottom: Image  #46 (line in Coconut source)
        outputWidth: int  #46 (line in Coconut source)
        outputHeight: int  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (partTop, partBottom, outputWidth, outputHeight,) = _coconut.data_field_getters(4)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('partTop', 'partBottom', 'outputWidth', 'outputHeight'))  #46 (line in Coconut source)
class BGFill(_coconut_union_Image, _coconut.NamedTuple("BGFill", [("outputWidth", 'int'), ("outputHeight", 'int')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('outputWidth', 'outputHeight')  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        outputWidth: int  #47 (line in Coconut source)
        outputHeight: int  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outputWidth, outputHeight,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outputWidth', 'outputHeight'))  #47 (line in Coconut source)

class Crop(_coconut_union_Image, _coconut.NamedTuple("Crop", [("croppedImage", 'Image'), ("leftSkip", 'int'), ("topSkip", 'int'), ("outputWidth", 'int'), ("outputHeight", 'int')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('croppedImage', 'leftSkip', 'topSkip', 'outputWidth', 'outputHeight')  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        croppedImage: Image  #49 (line in Coconut source)
        leftSkip: int  #49 (line in Coconut source)
        topSkip: int  #49 (line in Coconut source)
        outputWidth: int  #49 (line in Coconut source)
        outputHeight: int  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (croppedImage, leftSkip, topSkip, outputWidth, outputHeight,) = _coconut.data_field_getters(5)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('croppedImage', 'leftSkip', 'topSkip', 'outputWidth', 'outputHeight'))  #49 (line in Coconut source)

class EmptyImage(_coconut_union_Image, _coconut.collections.namedtuple("EmptyImage", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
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

if TYPE_CHECKING:  #32 (line in Coconut source)
    Image = HorizText | HorizJoin | VertJoin | BGFill | Crop | EmptyImage  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_Image.__union_variants__ = (HorizText, HorizJoin, VertJoin, BGFill, Crop, EmptyImage)  #32 (line in Coconut source)
    _coconut_union_Image.__union__ = _coconut_union_Image  #32 (line in Coconut source)
    Image = _coconut_union_Image  #32 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    def imageWidth(image: Image) -> int:  #69 (line in Coconut source)
        """imageWidth :: Image -> Int"""  #69 (line in Coconut source)

        if _coconut.isinstance(image, EmptyImage):  #72 (line in Coconut source)
            return 0  #72 (line in Coconut source)
        return image.outputWidth  #73 (line in Coconut source)


else:  #69 (line in Coconut source)
    @_coconut_match_params('0 image', {"image": 'Image', "return": 'int'})  #69 (line in Coconut source)
    def imageWidth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """imageWidth :: Image -> Int"""  #69 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not _coconut_match_check_1:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, EmptyImage):  #72 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is EmptyImage and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, EmptyImage, 'EmptyImage', 0)  #72 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)

                return 0  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("image" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("image")  #73 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_7  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                image = _coconut_match_set_name_image  #73 (line in Coconut source)

                return image.outputWidth  #73 (line in Coconut source)



        if _coconut_match_check_1 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def imageWidth', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




if TYPE_CHECKING:  #76 (line in Coconut source)
    def imageHeight(image: Image) -> int:  #76 (line in Coconut source)
        """imageHeight :: Image -> Int"""  #76 (line in Coconut source)

        if _coconut.isinstance(image, EmptyImage):  #79 (line in Coconut source)
            return 0  #79 (line in Coconut source)
        if _coconut.isinstance(image, HorizText):  #80 (line in Coconut source)
            return 1  #80 (line in Coconut source)
        return image.outputHeight  #81 (line in Coconut source)


else:  #76 (line in Coconut source)
    @_coconut_match_params('0 image', {"image": 'Image', "return": 'int'})  #76 (line in Coconut source)
    def imageHeight(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """imageHeight :: Image -> Int"""  #76 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_2:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, EmptyImage):  #79 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is EmptyImage and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, EmptyImage, 'EmptyImage', 0)  #79 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_2 = True  #79 (line in Coconut source)
            if _coconut_match_check_2:  #79 (line in Coconut source)

                return 0  #79 (line in Coconut source)

        if not _coconut_match_check_2:  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, HorizText):  #80 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is HorizText and _coconut.len(_coconut_match_temp_10) == 4 else _coconut_match_data_fields(_coconut_match_temp_10, HorizText, 'HorizText', 4)  #80 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_2 = True  #80 (line in Coconut source)
            if _coconut_match_check_2:  #80 (line in Coconut source)

                return 1  #80 (line in Coconut source)

        if not _coconut_match_check_2:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("image" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("image")  #81 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_12  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_2 = True  #81 (line in Coconut source)
            if _coconut_match_check_2:  #81 (line in Coconut source)
                image = _coconut_match_set_name_image  #81 (line in Coconut source)

                return image.outputHeight  #81 (line in Coconut source)



        if _coconut_match_check_2 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def imageHeight', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




if TYPE_CHECKING:  #84 (line in Coconut source)
    def horizJoin(left: Image, right: Image) -> Image:  #84 (line in Coconut source)
        """
    horizJoin :: Image -> Image -> Image
    -- side by side; under the shorter of them is a hole
    """  #84 (line in Coconut source)

        if _coconut.isinstance(left, EmptyImage):  #90 (line in Coconut source)
            return right  #90 (line in Coconut source)
        if _coconut.isinstance(right, EmptyImage):  #91 (line in Coconut source)
            return left  #91 (line in Coconut source)
        if _coconut.isinstance(left, HorizText) and _coconut.isinstance(right, HorizText) and _coconut.bool():  #95 (line in Coconut source)
            attr = left.attr  #95 (line in Coconut source)
            t1 = left.displayText  #95 (line in Coconut source)
            w1 = left.outputWidth  #95 (line in Coconut source)
            c1 = left.charWidth  #95 (line in Coconut source)
            t2 = right.displayText  #95 (line in Coconut source)
            w2 = right.outputWidth  #95 (line in Coconut source)
            c2 = right.charWidth  #95 (line in Coconut source)
            return HorizText(attr, t1 + t2, w1 + w2, c1 + c2)  #95 (line in Coconut source)
        height = max(imageHeight(left), imageHeight(right))  #97 (line in Coconut source)
        return HorizJoin(  #98 (line in Coconut source)
            _to_height(height, left),  #99 (line in Coconut source)
            _to_height(height, right),  #100 (line in Coconut source)
            imageWidth(left) + imageWidth(right),  #101 (line in Coconut source)
            height)  #102 (line in Coconut source)


else:  #84 (line in Coconut source)
    @_coconut_match_params('0 left, right', {"left": 'Image', "right": 'Image', "return": 'Image'})  #84 (line in Coconut source)
    def horizJoin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        """
    horizJoin :: Image -> Image -> Image
    -- side by side; under the shorter of them is a hole
    """  #84 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_3:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("right" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("right")  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, EmptyImage):  #90 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is EmptyImage and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, EmptyImage, 'EmptyImage', 0)  #90 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_14  #90 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_3 = True  #90 (line in Coconut source)
            if _coconut_match_check_3:  #90 (line in Coconut source)
                right = _coconut_match_set_name_right  #90 (line in Coconut source)

                return right  #90 (line in Coconut source)

        if not _coconut_match_check_3:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, EmptyImage):  #91 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is EmptyImage and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, EmptyImage, 'EmptyImage', 0)  #91 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_3 = True  #91 (line in Coconut source)
            if _coconut_match_check_3:  #91 (line in Coconut source)
                left = _coconut_match_set_name_left  #91 (line in Coconut source)

                return left  #91 (line in Coconut source)

        if not _coconut_match_check_3:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #92 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, HorizText)) and (_coconut.isinstance(_coconut_match_temp_19, HorizText)):  #92 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is HorizText and _coconut.len(_coconut_match_temp_18) == 4 else _coconut_match_data_fields(_coconut_match_temp_18, HorizText, 'HorizText', 4)  #92 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is HorizText and _coconut.len(_coconut_match_temp_19) == 4 else _coconut_match_data_fields(_coconut_match_temp_19, HorizText, 'HorizText', 4)  #92 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #92 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_20[0]  #92 (line in Coconut source)
                        _coconut_match_set_name_t1 = _coconut_match_temp_20[1]  #92 (line in Coconut source)
                        _coconut_match_set_name_w1 = _coconut_match_temp_20[2]  #92 (line in Coconut source)
                        _coconut_match_set_name_c1 = _coconut_match_temp_20[3]  #92 (line in Coconut source)
                        attr = _coconut_match_set_name_attr  #92 (line in Coconut source)
                        _coconut_match_set_name_t2 = _coconut_match_temp_21[1]  #92 (line in Coconut source)
                        _coconut_match_set_name_w2 = _coconut_match_temp_21[2]  #92 (line in Coconut source)
                        _coconut_match_set_name_c2 = _coconut_match_temp_21[3]  #92 (line in Coconut source)
                        if _coconut_match_temp_21[0] == attr:  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_3 = True  #92 (line in Coconut source)
            if _coconut_match_check_3:  #92 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #92 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #92 (line in Coconut source)
                w1 = _coconut_match_set_name_w1  #92 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #92 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #92 (line in Coconut source)
                w2 = _coconut_match_set_name_w2  #92 (line in Coconut source)
                c2 = _coconut_match_set_name_c2  #92 (line in Coconut source)

                return HorizText(attr, t1 + t2, w1 + w2, c1 + c2)  #95 (line in Coconut source)

        if not _coconut_match_check_3:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("right" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("left")  #96 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("right")  #96 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_22  #96 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_23  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_3 = True  #96 (line in Coconut source)
            if _coconut_match_check_3:  #96 (line in Coconut source)
                left = _coconut_match_set_name_left  #96 (line in Coconut source)
                right = _coconut_match_set_name_right  #96 (line in Coconut source)

                height = max(imageHeight(left), imageHeight(right))  #97 (line in Coconut source)
                return HorizJoin(  #98 (line in Coconut source)
                    _to_height(height, left),  #99 (line in Coconut source)
                    _to_height(height, right),  #100 (line in Coconut source)
                    imageWidth(left) + imageWidth(right),  #101 (line in Coconut source)
                    height)  #102 (line in Coconut source)



        if _coconut_match_check_3 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def horizJoin', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




if TYPE_CHECKING:  #106 (line in Coconut source)
    def vertJoin(top: Image, bottom: Image) -> Image:  #106 (line in Coconut source)
        """
    vertJoin :: Image -> Image -> Image
    -- one above the other; to the right of the narrower of them is a hole
    """  #106 (line in Coconut source)

        if _coconut.isinstance(top, EmptyImage):  #112 (line in Coconut source)
            return bottom  #112 (line in Coconut source)
        if _coconut.isinstance(bottom, EmptyImage):  #113 (line in Coconut source)
            return top  #113 (line in Coconut source)
        width = max(imageWidth(top), imageWidth(bottom))  #115 (line in Coconut source)
        return VertJoin(  #116 (line in Coconut source)
            _to_width(width, top),  #117 (line in Coconut source)
            _to_width(width, bottom),  #118 (line in Coconut source)
            width,  #119 (line in Coconut source)
            imageHeight(top) + imageHeight(bottom))  #120 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_match_params('0 top, bottom', {"top": 'Image', "bottom": 'Image', "return": 'Image'})  #106 (line in Coconut source)
    def vertJoin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """
    vertJoin :: Image -> Image -> Image
    -- one above the other; to the right of the narrower of them is a hole
    """  #106 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_4:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("bottom" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bottom")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, EmptyImage):  #112 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is EmptyImage and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, EmptyImage, 'EmptyImage', 0)  #112 (line in Coconut source)
                    _coconut_match_set_name_bottom = _coconut_match_temp_25  #112 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_4 = True  #112 (line in Coconut source)
            if _coconut_match_check_4:  #112 (line in Coconut source)
                bottom = _coconut_match_set_name_bottom  #112 (line in Coconut source)

                return bottom  #112 (line in Coconut source)

        if not _coconut_match_check_4:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("top" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, EmptyImage):  #113 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is EmptyImage and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, EmptyImage, 'EmptyImage', 0)  #113 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_4 = True  #113 (line in Coconut source)
            if _coconut_match_check_4:  #113 (line in Coconut source)
                top = _coconut_match_set_name_top  #113 (line in Coconut source)

                return top  #113 (line in Coconut source)

        if not _coconut_match_check_4:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bottom" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("top")  #114 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bottom")  #114 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_temp_29  #114 (line in Coconut source)
                _coconut_match_set_name_bottom = _coconut_match_temp_30  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_4 = True  #114 (line in Coconut source)
            if _coconut_match_check_4:  #114 (line in Coconut source)
                top = _coconut_match_set_name_top  #114 (line in Coconut source)
                bottom = _coconut_match_set_name_bottom  #114 (line in Coconut source)

                width = max(imageWidth(top), imageWidth(bottom))  #115 (line in Coconut source)
                return VertJoin(  #116 (line in Coconut source)
                    _to_width(width, top),  #117 (line in Coconut source)
                    _to_width(width, bottom),  #118 (line in Coconut source)
                    width,  #119 (line in Coconut source)
                    imageHeight(top) + imageHeight(bottom))  #120 (line in Coconut source)



        if _coconut_match_check_4 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def vertJoin', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




def _to_height(height: int, image: Image) -> Image:  #124 (line in Coconut source)
    _coconut_where_missing_0 = height - imageHeight(image)  #128 (line in Coconut source)
    _coconut_where_width_0 = imageWidth(image)  #129 (line in Coconut source)


    return (  #125 (line in Coconut source)
        image if _coconut_where_missing_0 <= 0 else VertJoin(image, BGFill(_coconut_where_width_0, _coconut_where_missing_0), _coconut_where_width_0, height))  #126 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_height)  #124 (line in Coconut source)


def _to_width(width: int, image: Image) -> Image:  #132 (line in Coconut source)
    _coconut_where_missing_1 = width - imageWidth(image)  #138 (line in Coconut source)
    _coconut_where_height_0 = imageHeight(image)  #139 (line in Coconut source)


    return (  #133 (line in Coconut source)
        image  #134 (line in Coconut source)
        if _coconut_where_missing_1 <= 0  #135 (line in Coconut source)
        else HorizJoin(image, BGFill(_coconut_where_missing_1, _coconut_where_height_0), width, _coconut_where_height_0))  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_width)  #132 (line in Coconut source)


if TYPE_CHECKING:  #142 (line in Coconut source)
    def rewriteAttrs(func: _coconut.typing.Callable[[Attr], Attr], image: Image) -> Image:  #142 (line in Coconut source)
        """rewriteAttrs :: (Attr -> Attr) -> Image -> Image"""  #142 (line in Coconut source)

        if _coconut.isinstance(image, HorizText):  #145 (line in Coconut source)
            attr = image.attr  #145 (line in Coconut source)
            text = image.displayText  #145 (line in Coconut source)
            _coconut_case_w_0 = image.outputWidth  #145 (line in Coconut source)
            c = image.charWidth  #145 (line in Coconut source)
            return HorizText(func(attr), text, _coconut_case_w_0, c)  #145 (line in Coconut source)
        if _coconut.isinstance(image, HorizJoin):  #146 (line in Coconut source)
            _coconut_case_l_0 = image.partLeft  #146 (line in Coconut source)
            r = image.partRight  #146 (line in Coconut source)
            _coconut_case_w_1 = image.outputWidth  #146 (line in Coconut source)
            _coconut_case_h_0 = image.outputHeight  #146 (line in Coconut source)
            return HorizJoin(  #146 (line in Coconut source)
                rewriteAttrs(func, _coconut_case_l_0), rewriteAttrs(func, r), _coconut_case_w_1, _coconut_case_h_0)  #147 (line in Coconut source)
        if _coconut.isinstance(image, VertJoin):  #149 (line in Coconut source)
            _coconut_case_t_0 = image.partTop  #149 (line in Coconut source)
            b = image.partBottom  #149 (line in Coconut source)
            _coconut_case_w_2 = image.outputWidth  #149 (line in Coconut source)
            _coconut_case_h_1 = image.outputHeight  #149 (line in Coconut source)
            return VertJoin(  #149 (line in Coconut source)
                rewriteAttrs(func, _coconut_case_t_0), rewriteAttrs(func, b), _coconut_case_w_2, _coconut_case_h_1)  #150 (line in Coconut source)
        if _coconut.isinstance(image, Crop):  #152 (line in Coconut source)
            inside = image.croppedImage  #152 (line in Coconut source)
            _coconut_case_l_1 = image.leftSkip  #152 (line in Coconut source)
            _coconut_case_t_1 = image.topSkip  #152 (line in Coconut source)
            _coconut_case_w_3 = image.outputWidth  #152 (line in Coconut source)
            _coconut_case_h_2 = image.outputHeight  #152 (line in Coconut source)
            return Crop(rewriteAttrs(func, inside), _coconut_case_l_1, _coconut_case_t_1, _coconut_case_w_3, _coconut_case_h_2)  #152 (line in Coconut source)
        return image  #153 (line in Coconut source)


else:  #142 (line in Coconut source)
    @_coconut_match_params('0 func, image', {"func": '_coconut.typing.Callable[[Attr], Attr]', "image": 'Image', "return": 'Image'})  #142 (line in Coconut source)
    def rewriteAttrs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        """rewriteAttrs :: (Attr -> Attr) -> Image -> Image"""  #142 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        if not _coconut_match_check_5:  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, HorizText):  #145 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is HorizText and _coconut.len(_coconut_match_temp_31) == 4 else _coconut_match_data_fields(_coconut_match_temp_31, HorizText, 'HorizText', 4)  #145 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_32[0]  #145 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_32[1]  #145 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_32[2]  #145 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_32[3]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_5 = True  #145 (line in Coconut source)
            if _coconut_match_check_5:  #145 (line in Coconut source)
                func = _coconut_match_set_name_func  #145 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #145 (line in Coconut source)
                text = _coconut_match_set_name_text  #145 (line in Coconut source)
                w = _coconut_match_set_name_w  #145 (line in Coconut source)
                c = _coconut_match_set_name_c  #145 (line in Coconut source)

                return HorizText(func(attr), text, w, c)  #145 (line in Coconut source)

        if not _coconut_match_check_5:  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #146 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, HorizJoin):  #146 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is HorizJoin and _coconut.len(_coconut_match_temp_33) == 4 else _coconut_match_data_fields(_coconut_match_temp_33, HorizJoin, 'HorizJoin', 4)  #146 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #146 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_34[0]  #146 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_34[1]  #146 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_34[2]  #146 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_34[3]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_5 = True  #146 (line in Coconut source)
            if _coconut_match_check_5:  #146 (line in Coconut source)
                func = _coconut_match_set_name_func  #146 (line in Coconut source)
                l = _coconut_match_set_name_l  #146 (line in Coconut source)
                r = _coconut_match_set_name_r  #146 (line in Coconut source)
                w = _coconut_match_set_name_w  #146 (line in Coconut source)
                h = _coconut_match_set_name_h  #146 (line in Coconut source)

                return HorizJoin(  #146 (line in Coconut source)
                    rewriteAttrs(func, l), rewriteAttrs(func, r), w, h)  #147 (line in Coconut source)

        if not _coconut_match_check_5:  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, VertJoin):  #149 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is VertJoin and _coconut.len(_coconut_match_temp_35) == 4 else _coconut_match_data_fields(_coconut_match_temp_35, VertJoin, 'VertJoin', 4)  #149 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_36[0]  #149 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_36[1]  #149 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_36[2]  #149 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_36[3]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_5 = True  #149 (line in Coconut source)
            if _coconut_match_check_5:  #149 (line in Coconut source)
                func = _coconut_match_set_name_func  #149 (line in Coconut source)
                t = _coconut_match_set_name_t  #149 (line in Coconut source)
                b = _coconut_match_set_name_b  #149 (line in Coconut source)
                w = _coconut_match_set_name_w  #149 (line in Coconut source)
                h = _coconut_match_set_name_h  #149 (line in Coconut source)

                return VertJoin(  #149 (line in Coconut source)
                    rewriteAttrs(func, t), rewriteAttrs(func, b), w, h)  #150 (line in Coconut source)

        if not _coconut_match_check_5:  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Crop):  #152 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Crop and _coconut.len(_coconut_match_temp_37) == 5 else _coconut_match_data_fields(_coconut_match_temp_37, Crop, 'Crop', 5)  #152 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_38[0]  #152 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_38[1]  #152 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_38[2]  #152 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_38[3]  #152 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_38[4]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_5 = True  #152 (line in Coconut source)
            if _coconut_match_check_5:  #152 (line in Coconut source)
                func = _coconut_match_set_name_func  #152 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #152 (line in Coconut source)
                l = _coconut_match_set_name_l  #152 (line in Coconut source)
                t = _coconut_match_set_name_t  #152 (line in Coconut source)
                w = _coconut_match_set_name_w  #152 (line in Coconut source)
                h = _coconut_match_set_name_h  #152 (line in Coconut source)

                return Crop(rewriteAttrs(func, inside), l, t, w, h)  #152 (line in Coconut source)

        if not _coconut_match_check_5:  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("image" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("image")  #153 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_temp_39  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_5 = True  #153 (line in Coconut source)
            if _coconut_match_check_5:  #153 (line in Coconut source)
                image = _coconut_match_set_name_image  #153 (line in Coconut source)

                return image  #153 (line in Coconut source)



        if _coconut_match_check_5 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rewriteAttrs', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




@_coconut_tco  #156 (line in Coconut source)
def ppImageStructure(image: Image) -> str:  #156 (line in Coconut source)
    """ppImageStructure :: Image -> String -- how it was put together, for debugging"""  #157 (line in Coconut source)
    return _coconut_tail_call_of(_structure)(0, image)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppImageStructure)  #156 (line in Coconut source)


def _structure(depth: int, image: Image) -> str:  #161 (line in Coconut source)
    _coconut_where_shown_0, _coconut_where_parts_0 = _parts(image)  #164 (line in Coconut source)


    return "  " * depth + "\n".join(  #161 (line in Coconut source)
        [_coconut_where_shown_0, *map(_coconut_partial(_structure, depth + 1), _coconut_where_parts_0)])  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_structure)  #161 (line in Coconut source)


if TYPE_CHECKING:  #167 (line in Coconut source)
    def _parts(image: Image) -> (_coconut.typing.Tuple[str, _coconut.typing.Sequence[Image]]):  #167 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #167 (line in Coconut source)
            if _coconut.isinstance(image, HorizText) or _coconut.isinstance(image, BGFill) or _coconut.isinstance(image, HorizJoin) or _coconut.isinstance(image, VertJoin) or _coconut.isinstance(image, Crop) or _coconut.isinstance(image, EmptyImage):  #167 (line in Coconut source)
                pass  #167 (line in Coconut source)
            else:  #167 (line in Coconut source)
                _coconut.match_must_be_total(image)  #167 (line in Coconut source)
        if _coconut.isinstance(image, HorizText):  #169 (line in Coconut source)
            _coconut_case_w_4 = image.outputWidth  #169 (line in Coconut source)
            return (f"HorizText({_coconut_case_w_4})", ())  #169 (line in Coconut source)
        if _coconut.isinstance(image, BGFill):  #170 (line in Coconut source)
            _coconut_case_w_5 = image.outputWidth  #170 (line in Coconut source)
            _coconut_case_h_3 = image.outputHeight  #170 (line in Coconut source)
            return (f"BGFill({_coconut_case_w_5},{_coconut_case_h_3})", ())  #170 (line in Coconut source)
        if _coconut.isinstance(image, HorizJoin):  #171 (line in Coconut source)
            _coconut_case_l_2 = image.partLeft  #171 (line in Coconut source)
            r = image.partRight  #171 (line in Coconut source)
            _coconut_case_w_6 = image.outputWidth  #171 (line in Coconut source)
            return (f"HorizJoin({_coconut_case_w_6})", (_coconut_case_l_2, r))  #171 (line in Coconut source)
        if _coconut.isinstance(image, VertJoin):  #172 (line in Coconut source)
            _coconut_case_t_2 = image.partTop  #172 (line in Coconut source)
            b = image.partBottom  #172 (line in Coconut source)
            _coconut_case_w_7 = image.outputWidth  #172 (line in Coconut source)
            _coconut_case_h_4 = image.outputHeight  #172 (line in Coconut source)
            return (f"VertJoin({_coconut_case_w_7}, {_coconut_case_h_4})", (_coconut_case_t_2, b))  #172 (line in Coconut source)
        if _coconut.isinstance(image, Crop):  #173 (line in Coconut source)
            inside = image.croppedImage  #173 (line in Coconut source)
            _coconut_case_l_3 = image.leftSkip  #173 (line in Coconut source)
            _coconut_case_t_3 = image.topSkip  #173 (line in Coconut source)
            _coconut_case_w_8 = image.outputWidth  #173 (line in Coconut source)
            _coconut_case_h_5 = image.outputHeight  #173 (line in Coconut source)
            return (f"Crop({_coconut_case_l_3},{_coconut_case_t_3},{_coconut_case_w_8},{_coconut_case_h_5})", (inside,))  #173 (line in Coconut source)
        if _coconut.isinstance(image, EmptyImage):  #174 (line in Coconut source)
            return ("EmptyImage", ())  #174 (line in Coconut source)


        raise _coconut.NotImplementedError  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    @_coconut_match_params('1 image', {"image": 'Image', "return": '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Image]])'})  #167 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        if not _coconut_match_check_6:  #169 (line in Coconut source)
            if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, HorizText):  #169 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is HorizText and _coconut.len(_coconut_match_temp_40) == 4 else _coconut_match_data_fields(_coconut_match_temp_40, HorizText, 'HorizText', 4)  #169 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_41[2]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_6 = True  #169 (line in Coconut source)
            if _coconut_match_check_6:  #169 (line in Coconut source)
                w = _coconut_match_set_name_w  #169 (line in Coconut source)

                return (f"HorizText({w})", ())  #169 (line in Coconut source)

        if not _coconut_match_check_6:  #170 (line in Coconut source)
            if _coconut_match_args_len == 1:  #170 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, BGFill):  #170 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is BGFill and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, BGFill, 'BGFill', 2)  #170 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #170 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_43[0]  #170 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_43[1]  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_6 = True  #170 (line in Coconut source)
            if _coconut_match_check_6:  #170 (line in Coconut source)
                w = _coconut_match_set_name_w  #170 (line in Coconut source)
                h = _coconut_match_set_name_h  #170 (line in Coconut source)

                return (f"BGFill({w},{h})", ())  #170 (line in Coconut source)

        if not _coconut_match_check_6:  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, HorizJoin):  #171 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is HorizJoin and _coconut.len(_coconut_match_temp_44) == 4 else _coconut_match_data_fields(_coconut_match_temp_44, HorizJoin, 'HorizJoin', 4)  #171 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_45[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_45[1]  #171 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_45[2]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_6 = True  #171 (line in Coconut source)
            if _coconut_match_check_6:  #171 (line in Coconut source)
                l = _coconut_match_set_name_l  #171 (line in Coconut source)
                r = _coconut_match_set_name_r  #171 (line in Coconut source)
                w = _coconut_match_set_name_w  #171 (line in Coconut source)

                return (f"HorizJoin({w})", (l, r))  #171 (line in Coconut source)

        if not _coconut_match_check_6:  #172 (line in Coconut source)
            if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, VertJoin):  #172 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is VertJoin and _coconut.len(_coconut_match_temp_46) == 4 else _coconut_match_data_fields(_coconut_match_temp_46, VertJoin, 'VertJoin', 4)  #172 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_47[0]  #172 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_47[1]  #172 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_47[2]  #172 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_47[3]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_6 = True  #172 (line in Coconut source)
            if _coconut_match_check_6:  #172 (line in Coconut source)
                t = _coconut_match_set_name_t  #172 (line in Coconut source)
                b = _coconut_match_set_name_b  #172 (line in Coconut source)
                w = _coconut_match_set_name_w  #172 (line in Coconut source)
                h = _coconut_match_set_name_h  #172 (line in Coconut source)

                return (f"VertJoin({w}, {h})", (t, b))  #172 (line in Coconut source)

        if not _coconut_match_check_6:  #173 (line in Coconut source)
            if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Crop):  #173 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Crop and _coconut.len(_coconut_match_temp_48) == 5 else _coconut_match_data_fields(_coconut_match_temp_48, Crop, 'Crop', 5)  #173 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_49[0]  #173 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_49[1]  #173 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_49[2]  #173 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_49[3]  #173 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_49[4]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_6 = True  #173 (line in Coconut source)
            if _coconut_match_check_6:  #173 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #173 (line in Coconut source)
                l = _coconut_match_set_name_l  #173 (line in Coconut source)
                t = _coconut_match_set_name_t  #173 (line in Coconut source)
                w = _coconut_match_set_name_w  #173 (line in Coconut source)
                h = _coconut_match_set_name_h  #173 (line in Coconut source)

                return (f"Crop({l},{t},{w},{h})", (inside,))  #173 (line in Coconut source)

        if not _coconut_match_check_6:  #174 (line in Coconut source)
            if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, EmptyImage):  #174 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is EmptyImage and _coconut.len(_coconut_match_temp_50) == 0 else _coconut_match_data_fields(_coconut_match_temp_50, EmptyImage, 'EmptyImage', 0)  #174 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_6 = True  #174 (line in Coconut source)
            if _coconut_match_check_6:  #174 (line in Coconut source)

                return ("EmptyImage", ())  #174 (line in Coconut source)



        if _coconut_match_check_6 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)




__all__ = [  #177 (line in Coconut source)
    "clipText",  #178 (line in Coconut source)
    "Image",  #179 (line in Coconut source)
    "imageWidth",  #180 (line in Coconut source)
    "imageHeight",  #181 (line in Coconut source)
    "horizJoin",  #182 (line in Coconut source)
    "vertJoin",  #183 (line in Coconut source)
    "rewriteAttrs",  #184 (line in Coconut source)
    "ppImageStructure",  #185 (line in Coconut source)
    "HorizText",  #186 (line in Coconut source)
    "HorizJoin",  #187 (line in Coconut source)
    "VertJoin",  #188 (line in Coconut source)
    "BGFill",  #189 (line in Coconut source)
    "Crop",  #190 (line in Coconut source)
    "EmptyImage"]  #191 (line in Coconut source)
