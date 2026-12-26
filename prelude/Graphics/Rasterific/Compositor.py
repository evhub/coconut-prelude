#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeeed415

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Graphics/Rasterific/Compositor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rasterific.Compositor: putting colors on top of others.

Pixels are bytes in here, a run of a row at a time, and each step goes over a
whole run. The colors of a pixel come first, then its alpha, if its type has
one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import re  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from functools import lru_cache  #11 (line in Coconut source)

from prelude.Codec.Picture.Internal import interleaved  #13 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #14 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #14 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #14 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA8  #14 (line in Coconut source)


class Layout(_coconut.NamedTuple("Layout", [("size", 'int'), ("hasAlpha", 'bool')])):  #17 (line in Coconut source)
    """How many bytes a pixel is, and whether the last one is an alpha."""  #18 (line in Coconut source)


    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('size', 'hasAlpha')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        size: int  #17 (line in Coconut source)
        hasAlpha: bool  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, hasAlpha,) = _coconut.data_field_getters(2)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'hasAlpha'))  #17 (line in Coconut source)

_LAYOUTS: T.Mapping[T.Any, Layout] = frozendict({  #21 (line in Coconut source)
    Pixel8: Layout(1, False),  #22 (line in Coconut source)
    PixelYA8: Layout(2, True),  #23 (line in Coconut source)
    PixelRGB8: Layout(3, False),  #24 (line in Coconut source)
    PixelRGBA8: Layout(4, True)})  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)


def layoutOf(pixelType: T.Any) -> Layout:  #29 (line in Coconut source)
    """How the pixels that can be drawn on are laid out."""  #30 (line in Coconut source)
    if pixelType not in _LAYOUTS:  #31 (line in Coconut source)
        raise TypeError(  #32 (line in Coconut source)
            f"can't draw with {pixelType.__name__}s, only with Pixel8s, PixelYA8s, PixelRGB8s, and PixelRGBA8s")  #33 (line in Coconut source)
    return _LAYOUTS[pixelType]  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutOf)  #29 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    def typeOfPixel(px: T.Any) -> T.Any:  #38 (line in Coconut source)

        if _coconut.isinstance(px, int):  #40 (line in Coconut source)
            _coconut_case_px_0 = px  #40 (line in Coconut source)
            return Pixel8  #40 (line in Coconut source)
        return type(px)  #41 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_match_params('0 px', {"px": 'T.Any', "return": 'T.Any'})  #38 (line in Coconut source)
    def typeOfPixel(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("px" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("px")  #40 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, int):  #40 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_0  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                px = _coconut_match_set_name_px  #40 (line in Coconut source)

                return Pixel8  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("px" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("px")  #41 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_temp_1  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                px = _coconut_match_set_name_px  #41 (line in Coconut source)

                return type(px)  #41 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def typeOfPixel', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




if TYPE_CHECKING:  #44 (line in Coconut source)
    def bytesOf(px: T.Any) -> bytes:  #44 (line in Coconut source)
        """A pixel."""  #44 (line in Coconut source)

        if _coconut.isinstance(px, int):  #47 (line in Coconut source)
            _coconut_case_px_1 = px  #47 (line in Coconut source)
            return bytes([_coconut_case_px_1,])  #47 (line in Coconut source)
        return bytes(px)  #48 (line in Coconut source)


# x / 255, rounded, for every x that two bytes can make
else:  #44 (line in Coconut source)
    @_coconut_match_params('0 px', {"px": 'T.Any', "return": 'bytes'})  #44 (line in Coconut source)
    def bytesOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """A pixel."""  #44 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
        if not _coconut_match_check_1:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("px" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("px")  #47 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, int):  #47 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_2  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_1 = True  #47 (line in Coconut source)
            if _coconut_match_check_1:  #47 (line in Coconut source)
                px = _coconut_match_set_name_px  #47 (line in Coconut source)

                return bytes([px,])  #47 (line in Coconut source)

        if not _coconut_match_check_1:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("px" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("px")  #48 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_temp_3  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_1 = True  #48 (line in Coconut source)
            if _coconut_match_check_1:  #48 (line in Coconut source)
                px = _coconut_match_set_name_px  #48 (line in Coconut source)

                return bytes(px)  #48 (line in Coconut source)




        if _coconut_match_check_1 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bytesOf', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




_DIVIDED = bytes(((x + 128 + ((x + 128) >> 8)) >> 8 for x in range(255 * 255 + 1)))  #52 (line in Coconut source)


def modulate(x: int, y: int) -> int:  #55 (line in Coconut source)
    """
    modulate :: Modulable a => a -> a -> a
    -- their product, where 255 is 1
    """  #59 (line in Coconut source)
    return _DIVIDED[x * y]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modulate)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def modulated(row: bytes, by: bytes, size: int) -> bytes:  #63 (line in Coconut source)
    """modulate, for each component of pixels that have size of them, and one byte for each pixel."""  #64 (line in Coconut source)
    return _coconut_tail_call_of(interleaved)((bytes(map(modulate, row[i::size], by)) for i in range(size)))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modulated)  #63 (line in Coconut source)


def mixed(covered: int, below: bytes, above: bytes) -> bytes:  #68 (line in Coconut source)
    """Somewhere between two runs of components."""  #69 (line in Coconut source)
    left = 255 - covered  #70 (line in Coconut source)
    return bytes((_DIVIDED[covered * x + left * y] for x, y in zip(above, below)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mixed)  #68 (line in Coconut source)


@lru_cache(maxsize=1024)  #74 (line in Coconut source)
@_coconut_tco  #75 (line in Coconut source)
def _mixer(covered: int, above: int) -> bytes:  #75 (line in Coconut source)
    """What each component turns into under one that's always the same."""  #76 (line in Coconut source)
    return _coconut_tail_call_of(mixed)(covered, bytes(range(256)), bytes([above,]) * 256)  #77 (line in Coconut source)


# (runs of alphas, or of a mask, that are the same all the way)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mixer)  #74 (line in Coconut source)


_SAME = re.compile(br"(?s)\x00+|\xff+|[^\x00\xff]+")  #81 (line in Coconut source)


def spans(row: bytes) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int, _coconut.typing.Optional[int]])]:  #84 (line in Coconut source)
    """The runs of a row that are all 0, all 255, or (None) something else, and where they start and end."""  #85 (line in Coconut source)
    return ((  #86 (line in Coconut source)
            found.start(),  #88 (line in Coconut source)
            found.end(),  #89 (line in Coconut source)
            row[found.start()] if row[found.start()] in (0, 255) else None)  #90 (line in Coconut source)
        for found in _SAME.finditer(row))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spans)  #84 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def overSolid(  #96 (line in Coconut source)
    below: bytes,  #97 (line in Coconut source)
    layout: Layout,  #98 (line in Coconut source)
    covered: int,  #99 (line in Coconut source)
    color: bytes,  #100 (line in Coconut source)
    opacity: int  #101 (line in Coconut source)
    ) -> bytes:  #102 (line in Coconut source)
    """One color, on top of a run of pixels, of which some amount (from 0 to 255) is covered."""  #103 (line in Coconut source)
    cover = _DIVIDED[covered * opacity]  #104 (line in Coconut source)
    amount = len(below) // layout.size  #105 (line in Coconut source)
    if cover == 255:  #106 (line in Coconut source)
        return (color + b"\xff" if layout.hasAlpha else color) * amount  #107 (line in Coconut source)
    elif layout.hasAlpha and not _opaque(below, layout):  #108 (line in Coconut source)
        return _coconut_tail_call_of(_over)(below, layout, bytes([cover,]) * amount, color * amount)  #109 (line in Coconut source)
    elif amount == 1:  #110 (line in Coconut source)
        return _coconut_tail_call_of(mixed)(cover, below, color + b"\xff" if layout.hasAlpha else color)  #111 (line in Coconut source)
    planes = [  #112 (line in Coconut source)
        below[i::layout.size].translate(_mixer(cover, above))  #113 (line in Coconut source)
        for i, above in enumerate(color)]  #114 (line in Coconut source)
    return _coconut_tail_call_of(interleaved)([*planes, b"\xff" * amount] if layout.hasAlpha else planes)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overSolid)  #96 (line in Coconut source)


def _opaque(row: bytes, layout: Layout) -> bool:  #119 (line in Coconut source)
    alphas = row[layout.size - 1::layout.size]  #120 (line in Coconut source)
    return alphas.count(b"\xff") == len(alphas)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opaque)  #119 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def overRow(  #124 (line in Coconut source)
    below: bytes,  #125 (line in Coconut source)
    layout: Layout,  #126 (line in Coconut source)
    covered: int,  #127 (line in Coconut source)
    above: bytes,  #128 (line in Coconut source)
    its_layout: Layout  #129 (line in Coconut source)
    ) -> bytes:  #130 (line in Coconut source)
    """Pixels, on top of a run of others, of which some amount is covered."""  #131 (line in Coconut source)
    size = its_layout.size  #132 (line in Coconut source)
    if not its_layout.hasAlpha:  #133 (line in Coconut source)
        amount = len(above) // size  #134 (line in Coconut source)
        return _coconut_tail_call_of(_onto)(below, layout, bytes([covered,]) * amount, above, covered == 255)  #135 (line in Coconut source)
    alphas = above[size - 1::size]  #136 (line in Coconut source)
    colors = interleaved((above[i::size] for i in range(size - 1)))  #137 (line in Coconut source)
    return b"".join(  #138 (line in Coconut source)
        (under if alpha == 0  #139 (line in Coconut source)
        else _onto(  #140 (line in Coconut source)
            under,  #141 (line in Coconut source)
            layout,  #142 (line in Coconut source)
            bytes([covered,]) * (end - start) if alpha == 255 else bytes(  #143 (line in Coconut source)
                (_DIVIDED[covered * x] for x in alphas[start:end])),  #144 (line in Coconut source)
            colors[start * (size - 1):end * (size - 1)],  #146 (line in Coconut source)
            alpha == 255 and covered == 255)  #147 (line in Coconut source)
        for start, end, alpha in spans(alphas)  #149 (line in Coconut source)
        for under in [below[start * layout.size:end * layout.size],]))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overRow)  #124 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _onto(  #154 (line in Coconut source)
    below: bytes,  #155 (line in Coconut source)
    layout: Layout,  #156 (line in Coconut source)
    covers: bytes,  #157 (line in Coconut source)
    colors: bytes,  #158 (line in Coconut source)
    is_all: bool  #159 (line in Coconut source)
    ) -> bytes:  #160 (line in Coconut source)
    """Colors without alphas, of which some amount of each is covered."""  #161 (line in Coconut source)
    if not is_all:  #162 (line in Coconut source)
        return _coconut_tail_call_of(_over)(below, layout, covers, colors)  #163 (line in Coconut source)
    elif not layout.hasAlpha:  #164 (line in Coconut source)
        return colors  #165 (line in Coconut source)
    size = layout.size - 1  #166 (line in Coconut source)
    return _coconut_tail_call_of(interleaved)(  #167 (line in Coconut source)
        [*(colors[i::size] for i in range(size)), b"\xff" * (len(colors) // size)])  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_onto)  #154 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _over(below: bytes, layout: Layout, covers: bytes, colors: bytes) -> bytes:  #172 (line in Coconut source)
    """The same, for amounts that differ, and with alphas below."""  #173 (line in Coconut source)
    size, has_alpha = layout  #174 (line in Coconut source)
    count_ = size - 1 if has_alpha else size  #175 (line in Coconut source)
    if not has_alpha or _opaque(below, layout):  #176 (line in Coconut source)
        planes = [  #177 (line in Coconut source)
            bytes(  #178 (line in Coconut source)
                (_DIVIDED[c * x + (255 - c) * y]  #179 (line in Coconut source)
                for c, x, y in zip(covers, colors[i::count_], below[i::size])))  #180 (line in Coconut source)
            for i in range(count_)]  #182 (line in Coconut source)
        return _coconut_tail_call_of(interleaved)([*planes, b"\xff" * len(covers)] if has_alpha else planes)  #184 (line in Coconut source)
    behind = [  #185 (line in Coconut source)
        _DIVIDED[(255 - c) * alpha] for c, alpha in zip(covers, below[size - 1::size])]  #186 (line in Coconut source)
    alphas = bytes((map)(_coconut_partial(min, 255), map((_coconut.operator.add), covers, behind)))  #188 (line in Coconut source)
    # (what's behind is less visible the more of it is covered)
    return _coconut_tail_call_of(interleaved)([*(  #190 (line in Coconut source)
            bytes(  #192 (line in Coconut source)
                (min(255, (c * x + b * y + alpha // 2) // alpha) if alpha else 0  #193 (line in Coconut source)
                for c,  #194 (line in Coconut source)
                b,  #195 (line in Coconut source)
                alpha,  #196 (line in Coconut source)
                x,  #197 (line in Coconut source)
                y in zip(covers, behind, alphas, colors[i::count_], below[i::size])))  #198 (line in Coconut source)
            for i in range(count_)),  #200 (line in Coconut source)
        alphas])  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #172 (line in Coconut source)


__all__ = [  #206 (line in Coconut source)
    "Layout",  #207 (line in Coconut source)
    "layoutOf",  #208 (line in Coconut source)
    "typeOfPixel",  #209 (line in Coconut source)
    "bytesOf",  #210 (line in Coconut source)
    "modulate",  #211 (line in Coconut source)
    "modulated",  #212 (line in Coconut source)
    "mixed",  #213 (line in Coconut source)
    "spans",  #214 (line in Coconut source)
    "overSolid",  #215 (line in Coconut source)
    "overRow"]  #216 (line in Coconut source)
