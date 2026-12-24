#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb10e09ea

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Codec/Picture/HDR.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.HDR: Radiance's files, which can have any amount of light.

    decodeHDR(contents).__fmap__(toneMapping$(1.5))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import re  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)
from array import array  #9 (line in Coconut source)
from math import frexp  #10 (line in Coconut source)
from math import ldexp  #10 (line in Coconut source)

from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Codec.Picture.Internal import decoding  #14 (line in Coconut source)
from prelude.Codec.Picture.Internal import ImageError  #14 (line in Coconut source)
from prelude.Codec.Picture.Internal import interleaved  #14 (line in Coconut source)
from prelude.Codec.Picture.Internal import take_bytes  #14 (line in Coconut source)
from prelude.Codec.Picture.Metadata import basicMetadata  #15 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #15 (line in Coconut source)
from prelude.Codec.Picture.Metadata import SourceHDR  #15 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #16 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBF  #16 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #17 (line in Coconut source)

# (each pixel has a byte for each color, and one that says what to multiply them by)
_HEADER = re.compile(br"#\?(?:RADIANCE|RGBE)\n((?:.*\n)*?)\n[-+][XY] (\d+) [-+][XY] (\d+)\n")  #20 (line in Coconut source)
_SCALES = [0.0, *(ldexp(1.0, exponent - 136) for exponent in range(1, 256))]  #21 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[Image[PixelRGBF], Metadatas]):  #24 (line in Coconut source)
    found = _HEADER.match(contents)  #25 (line in Coconut source)
    if found is None:  #26 (line in Coconut source)
        raise ImageError("Invalid radiance file signature")  #27 (line in Coconut source)
    formats = re.findall(br"^FORMAT=(.*)$", found[1], re.MULTILINE)  #28 (line in Coconut source)
    if len(formats) != 1:  #29 (line in Coconut source)
        raise ImageError("Multiple radiance format specified" if formats else "No radiance format specified")  #30 (line in Coconut source)
    if formats[0].strip() not in (b"32-bit_rle_rgbe", b"32-bit_rle_xyze"):  #31 (line in Coconut source)
        raise ImageError("Unrecognized Radiance format")  #32 (line in Coconut source)
    height, width = int(found[2]), int(found[3])  #33 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #35 (line in Coconut source)
    def next_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #35 (line in Coconut source)
        _coconut_match_check_0 = False  #35 (line in Coconut source)
        if TYPE_CHECKING:  #35 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_sentinel  #35 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #35 (line in Coconut source)
            at = _coconut_sentinel  #35 (line in Coconut source)
            left = _coconut_sentinel  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        if _coconut_match_args_len == 1:  #35 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #35 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #35 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_0[0]  #35 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_0[1]  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
        if _coconut_match_check_0:  #35 (line in Coconut source)
            at = _coconut_match_set_name_at  #35 (line in Coconut source)
            left = _coconut_match_set_name_left  #35 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #35 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_line((at, left)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #35 (line in Coconut source)
        if _coconut_match_check_0 is False:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_line((at, left)):', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)

        if not left:  #36 (line in Coconut source)
            return None  #37 (line in Coconut source)
        line, after = _line(contents, at, width)  #38 (line in Coconut source)
        return (line, (after, left - 1))  #39 (line in Coconut source)

    if TYPE_CHECKING:  #35 (line in Coconut source)
        @_coconut_match_signature(next_line)  # type: ignore  #35 (line in Coconut source)
        def next_line(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #35 (line in Coconut source)


    pixels = b"".join(unfold(next_line, (found.end(), height)))  #41 (line in Coconut source)
    scales = [_SCALES[exponent] for exponent in pixels[3::4]]  #42 (line in Coconut source)
    colors = array("f", bytes(12 * width * height))  #43 (line in Coconut source)
    consume(  #44 (line in Coconut source)
        (colors.__setitem__(slice(i, None, 3), array("f", map((_coconut.operator.mul), pixels[i::4], scales))) for i in range(3)))  #45 (line in Coconut source)
    return (Image(width, height, colors, PixelRGBF), basicMetadata(SourceHDR(), width, height))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #24 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _line(contents: bytes, at: int, width: int) -> (_coconut.typing.Tuple[bytes, int]):  #50 (line in Coconut source)
    """A row of pixels, and where the next one starts."""  #51 (line in Coconut source)
    start = take_bytes(contents, at, 4)  #52 (line in Coconut source)
    if start[:2] != b"\x02\x02":  #53 (line in Coconut source)
        return _coconut_tail_call_of(_old_line)(contents, at, width)  #54 (line in Coconut source)
    if start[2] << 8 | start[3] != width:  #55 (line in Coconut source)
        raise ImageError("Invalid sanline size")  #56 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #58 (line in Coconut source)
    def next_run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #58 (line in Coconut source)
        """Some of the row, all of whose first bytes come before all of its second ones, and so on."""  #59 (line in Coconut source)
        _coconut_match_check_1 = False  #58 (line in Coconut source)
        if TYPE_CHECKING:  #58 (line in Coconut source)
            _coconut_match_set_name_place = _coconut_sentinel  #58 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #58 (line in Coconut source)
            place = _coconut_sentinel  #58 (line in Coconut source)
            left = _coconut_sentinel  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        if _coconut_match_args_len == 1:  #58 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #58 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #58 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_1[0]  #58 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_1[1]  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_1 = True  #58 (line in Coconut source)
        if _coconut_match_check_1:  #58 (line in Coconut source)
            place = _coconut_match_set_name_place  #58 (line in Coconut source)
            left = _coconut_match_set_name_left  #58 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #58 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_run((place, left)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
        if _coconut_match_check_1 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((place, left)):', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)


        if left <= 0:  #60 (line in Coconut source)
            return None  #61 (line in Coconut source)
        code = take_bytes(contents, place, 1)[0]  #62 (line in Coconut source)
        if code > 128:  #63 (line in Coconut source)
            return ((take_bytes(contents, place + 1, 1) * (code & 127), place + 2), (place + 2, left - (code & 127)))  #64 (line in Coconut source)
        after = place + 1 + code  #65 (line in Coconut source)
        return ((take_bytes(contents, place + 1, code), after), (after, left - code if code else 0))  #66 (line in Coconut source)

    if TYPE_CHECKING:  #58 (line in Coconut source)
        @_coconut_match_signature(next_run)  # type: ignore  #58 (line in Coconut source)
        def next_run(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #58 (line in Coconut source)


    runs = list(unfold(next_run, (at + 4, 4 * width)))  #68 (line in Coconut source)
    whole = b"".join((run for run, _ in runs))  #69 (line in Coconut source)
    if len(whole) != 4 * width:  #70 (line in Coconut source)
        raise ImageError("Out of bound HDR scanline")  #71 (line in Coconut source)
    return (interleaved((whole[i * width:(i + 1) * width] for i in range(4))), runs[-1][1])  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #50 (line in Coconut source)


def _old_line(contents: bytes, at: int, width: int) -> (_coconut.typing.Tuple[bytes, int]):  #75 (line in Coconut source)
    """A row whose pixels are together, where (1, 1, 1, n) means n more of the pixel before it."""  #76 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #78 (line in Coconut source)
    def next_run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #78 (line in Coconut source)
        _coconut_match_check_2 = False  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_match_set_name_place = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_shift = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #78 (line in Coconut source)
            place = _coconut_sentinel  #78 (line in Coconut source)
            before = _coconut_sentinel  #78 (line in Coconut source)
            shift = _coconut_sentinel  #78 (line in Coconut source)
            left = _coconut_sentinel  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if _coconut_match_args_len == 1:  #78 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #78 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 4):  #78 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_2[0]  #78 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_2[1]  #78 (line in Coconut source)
                _coconut_match_set_name_shift = _coconut_match_temp_2[2]  #78 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_2[3]  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_2 = True  #78 (line in Coconut source)
        if _coconut_match_check_2:  #78 (line in Coconut source)
            place = _coconut_match_set_name_place  #78 (line in Coconut source)
            before = _coconut_match_set_name_before  #78 (line in Coconut source)
            shift = _coconut_match_set_name_shift  #78 (line in Coconut source)
            left = _coconut_match_set_name_left  #78 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #78 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_run((place, before, shift, left)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
        if _coconut_match_check_2 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((place, before, shift, left)):', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)

        if left <= 0:  #79 (line in Coconut source)
            return None  #80 (line in Coconut source)
        pixel = take_bytes(contents, place, 4)  #81 (line in Coconut source)
        if pixel[:3] != b"\x01\x01\x01":  #82 (line in Coconut source)
            return ((pixel, place + 4), (place + 4, pixel, 0, left - 1))  #83 (line in Coconut source)
        times = pixel[3] << shift  #84 (line in Coconut source)
        return ((before * min(times, left), place + 4), (place + 4, before, shift + 8, left - times))  #85 (line in Coconut source)

    if TYPE_CHECKING:  #78 (line in Coconut source)
        @_coconut_match_signature(next_run)  # type: ignore  #78 (line in Coconut source)
        def next_run(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #78 (line in Coconut source)


    runs = list(unfold(next_run, (at, bytes(4), 0, width)))  #87 (line in Coconut source)
    return (b"".join((run for run, _ in runs)), runs[-1][1])  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_old_line)  #75 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def decodeHDR(contents: bytes) -> Either[str, Image[PixelRGBF]]:  #91 (line in Coconut source)
    """
    decodeHDR :: ByteString -> Either String DynamicImage
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(decodeHDRWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHDR)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def decodeHDRWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[PixelRGBF], Metadatas])]:  #98 (line in Coconut source)
    """
    decodeHDRWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHDRWithMetadata)  #98 (line in Coconut source)


def _header(img: Image[PixelRGBF]) -> bytes:  #105 (line in Coconut source)
    if img.pixelType is not PixelRGBF:  #106 (line in Coconut source)
        raise TypeError(f"HDR files can't have {img.pixelType.__name__}s (convertImage changes their type)")  #107 (line in Coconut source)
    return b"#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n" % (img.imageHeight, img.imageWidth)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #105 (line in Coconut source)


def _packed(img: Image[PixelRGBF]) -> bytes:  #111 (line in Coconut source)
    """The four bytes of each pixel."""  #112 (line in Coconut source)

    def packed(r: float, g: float, b: float) -> (_coconut.typing.Tuple[int, int, int, int]):  #114 (line in Coconut source)
        most = max(r, g, b)  #115 (line in Coconut source)
        if most <= 1e-32:  #116 (line in Coconut source)
            return (0, 0, 0, 0)  #117 (line in Coconut source)
        part, exponent = frexp(most)  #118 (line in Coconut source)
        scale = part * 256 / most  #119 (line in Coconut source)
        return (int(max(0, r) * scale), int(max(0, g) * scale), int(max(0, b) * scale), exponent + 128)  #120 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(packed, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "int": lambda: int})  #114 (line in Coconut source)


    return bytes(flatten(map(packed, img.imageData[0::3], img.imageData[1::3], img.imageData[2::3])))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_packed)  #111 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def encodeHDR(img: Image[PixelRGBF]) -> bytes:  #125 (line in Coconut source)
    """
    encodeHDR :: Image PixelRGBF -> ByteString
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(encodeRawHDR)(img)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeHDR)  #125 (line in Coconut source)


def encodeRawHDR(img: Image[PixelRGBF]) -> bytes:  #132 (line in Coconut source)
    """
    encodeRawHDR :: Image PixelRGBF -> ByteString
    """  #135 (line in Coconut source)
    return _header(img) + _packed(img)  #136 (line in Coconut source)


# at least four of the same byte, or bytes that aren't the start of that many
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeRawHDR)  #132 (line in Coconut source)


_RUNS = re.compile(br"(.)\1{3,126}|(?:(?!(.)\2{3}).){1,127}", re.DOTALL)  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def encodeRLENewStyleHDR(img: Image[PixelRGBF]) -> bytes:  #143 (line in Coconut source)
    """
    encodeRLENewStyleHDR :: Image PixelRGBF -> ByteString
    -- compressed
    """  #147 (line in Coconut source)
    width = img.imageWidth  #148 (line in Coconut source)
    if not 8 <= width < 32768:  #149 (line in Coconut source)
        return _coconut_tail_call_of(encodeRawHDR)(img)  #150 (line in Coconut source)
    pixels = _packed(img)  #151 (line in Coconut source)

    def squeezed(run: T.Match[bytes]) -> bytes:  #153 (line in Coconut source)
        return bytes([128 | len(run[0]), run[0][0]]) if run[1] is not None else bytes([len(run[0]),]) + run[0]  #154 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(squeezed, None, lambda: {"T": lambda: T, "bytes": lambda: bytes})  #153 (line in Coconut source)


    def line(y: int) -> bytes:  #156 (line in Coconut source)
        inside = pixels[y * width * 4:(y + 1) * width * 4]  #157 (line in Coconut source)
        return b"\x02\x02" + width.to_bytes(2, "big") + b"".join((_RUNS.sub(squeezed, inside[i::4]) for i in range(4)))  #158 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(line, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #156 (line in Coconut source)


    return _header(img) + b"".join(map(line, range(img.imageHeight)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeRLENewStyleHDR)  #143 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def writeHDR(path: str, img: Image[PixelRGBF]) -> IO[Unit]:  #163 (line in Coconut source)
    """
    writeHDR :: FilePath -> Image PixelRGBF -> IO ()
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeHDR(img))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeHDR)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def writeRLENewStyleHDR(path: str, img: Image[PixelRGBF]) -> IO[Unit]:  #170 (line in Coconut source)
    """
    writeRLENewStyleHDR :: FilePath -> Image PixelRGBF -> IO ()
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeRLENewStyleHDR(img))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeRLENewStyleHDR)  #170 (line in Coconut source)


__all__ = [  #177 (line in Coconut source)
    "decodeHDR",  #178 (line in Coconut source)
    "decodeHDRWithMetadata",  #179 (line in Coconut source)
    "encodeHDR",  #180 (line in Coconut source)
    "encodeRawHDR",  #181 (line in Coconut source)
    "encodeRLENewStyleHDR",  #182 (line in Coconut source)
    "writeHDR",  #183 (line in Coconut source)
    "writeRLENewStyleHDR"]  #184 (line in Coconut source)
