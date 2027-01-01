#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf2fd5c0a

# Compiled with Coconut version 3.4.0-post_dev142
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



import re  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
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
_HEADER = re.compile(  #20 (line in Coconut source)
    br"#\?(?:RADIANCE|RGBE)\n((?:.*\n)*?)\n[-+][XY] (\d+) [-+][XY] (\d+)\n")  #21 (line in Coconut source)
_SCALES = [0.0, *(ldexp(1.0, exponent - 136) for exponent in range(1, 256))]  #23 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[Image[PixelRGBF], Metadatas]):  #26 (line in Coconut source)
    found = _HEADER.match(contents)  #27 (line in Coconut source)
    if found is None:  #28 (line in Coconut source)
        raise ImageError("Invalid radiance file signature")  #29 (line in Coconut source)
    formats = re.findall(br"^FORMAT=(.*)$", found[1], re.MULTILINE)  #30 (line in Coconut source)
    if len(formats) != 1:  #31 (line in Coconut source)
        raise ImageError(  #32 (line in Coconut source)
            "Multiple radiance format specified"  #33 (line in Coconut source)
            if formats  #34 (line in Coconut source)
            else "No radiance format specified")  #35 (line in Coconut source)
    if formats[0].strip() not in (b"32-bit_rle_rgbe", b"32-bit_rle_xyze"):  #37 (line in Coconut source)
        raise ImageError("Unrecognized Radiance format")  #38 (line in Coconut source)
    height, width = int(found[2]), int(found[3])  #39 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #41 (line in Coconut source)
    def next_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #41 (line in Coconut source)
        if TYPE_CHECKING:  #41 (line in Coconut source)
            _coconut_match_set_name_at = _coconut.unmatched  #41 (line in Coconut source)
            _coconut_match_set_name_left = _coconut.unmatched  #41 (line in Coconut source)
            at = _coconut.unmatched  #41 (line in Coconut source)
            left = _coconut.unmatched  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_line((at, left))', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #41 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_line((at, left))', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)
        _coconut_match_set_name_at = _coconut_match_temp_0[0]  #41 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_temp_0[1]  #41 (line in Coconut source)
        if _coconut_match_kwargs:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_line((at, left))', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)
        at = _coconut_match_set_name_at  #41 (line in Coconut source)
        left = _coconut_match_set_name_left  #41 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #41 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_line((at, left))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #41 (line in Coconut source)

        if not left:  #42 (line in Coconut source)
            return None  #43 (line in Coconut source)
        line, after = _line(contents, at, width)  #44 (line in Coconut source)
        return (line, (after, left - 1))  #45 (line in Coconut source)

    if TYPE_CHECKING:  #41 (line in Coconut source)
        @_coconut_match_signature(next_line)  # type: ignore  #41 (line in Coconut source)
        def next_line(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #41 (line in Coconut source)


    pixels = b"".join(unfold(next_line, (found.end(), height)))  #47 (line in Coconut source)
    scales = [_SCALES[exponent] for exponent in pixels[3::4]]  #48 (line in Coconut source)
    colors = array("f", bytes(12 * width * height))  #49 (line in Coconut source)
    consume(  #50 (line in Coconut source)
        (colors.__setitem__(slice(i, None, 3), array("f", map((_coconut.operator.mul), pixels[i::4], scales)))  #51 (line in Coconut source)
        for i in range(3)))  #52 (line in Coconut source)
    return (  #54 (line in Coconut source)
        Image(width, height, colors, PixelRGBF),  #55 (line in Coconut source)
        basicMetadata(SourceHDR(), width, height))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #26 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _line(contents: bytes, at: int, width: int) -> (_coconut.typing.Tuple[bytes, int]):  #60 (line in Coconut source)
    """A row of pixels, and where the next one starts."""  #61 (line in Coconut source)
    start = take_bytes(contents, at, 4)  #62 (line in Coconut source)
    if start[:2] != b"\x02\x02":  #63 (line in Coconut source)
        return _coconut_tail_call_of(_old_line)(contents, at, width)  #64 (line in Coconut source)
    if start[2] << 8 | start[3] != width:  #65 (line in Coconut source)
        raise ImageError("Invalid sanline size")  #66 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #68 (line in Coconut source)
    def next_run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #68 (line in Coconut source)
        """Some of the row, all of whose first bytes come before all of its second ones, and so on."""  #69 (line in Coconut source)
        if TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_match_set_name_place = _coconut.unmatched  #68 (line in Coconut source)
            _coconut_match_set_name_left = _coconut.unmatched  #68 (line in Coconut source)
            place = _coconut.unmatched  #68 (line in Coconut source)
            left = _coconut.unmatched  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((place, left))', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[0]  #68 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((place, left))', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)
        _coconut_match_set_name_place = _coconut_match_temp_1[0]  #68 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_temp_1[1]  #68 (line in Coconut source)
        if _coconut_match_kwargs:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((place, left))', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)
        place = _coconut_match_set_name_place  #68 (line in Coconut source)
        left = _coconut_match_set_name_left  #68 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #68 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_run((place, left))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #68 (line in Coconut source)


        if left <= 0:  #70 (line in Coconut source)
            return None  #71 (line in Coconut source)
        code = take_bytes(contents, place, 1)[0]  #72 (line in Coconut source)
        if code > 128:  #73 (line in Coconut source)
            return (  #74 (line in Coconut source)
                (take_bytes(contents, place + 1, 1) * (code & 127), place + 2),  #75 (line in Coconut source)
                (place + 2, left - (code & 127)))  #76 (line in Coconut source)
        after = place + 1 + code  #78 (line in Coconut source)
        return (  #79 (line in Coconut source)
            (take_bytes(contents, place + 1, code), after),  #80 (line in Coconut source)
            (after, left - code if code else 0))  #81 (line in Coconut source)

    if TYPE_CHECKING:  #68 (line in Coconut source)
        @_coconut_match_signature(next_run)  # type: ignore  #68 (line in Coconut source)
        def next_run(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #68 (line in Coconut source)


    runs = list(unfold(next_run, (at + 4, 4 * width)))  #84 (line in Coconut source)
    whole = b"".join((run for run, _ in runs))  #85 (line in Coconut source)
    if len(whole) != 4 * width:  #86 (line in Coconut source)
        raise ImageError("Out of bound HDR scanline")  #87 (line in Coconut source)
    return (  #88 (line in Coconut source)
        interleaved((whole[i * width:(i + 1) * width] for i in range(4))), runs[-1][1])  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #60 (line in Coconut source)


def _old_line(contents: bytes, at: int, width: int) -> (_coconut.typing.Tuple[bytes, int]):  #93 (line in Coconut source)
    """A row whose pixels are together, where (1, 1, 1, n) means n more of the pixel before it."""  #94 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #96 (line in Coconut source)
    def next_run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_match_set_name_place = _coconut.unmatched  #96 (line in Coconut source)
            _coconut_match_set_name_before = _coconut.unmatched  #96 (line in Coconut source)
            _coconut_match_set_name_shift = _coconut.unmatched  #96 (line in Coconut source)
            _coconut_match_set_name_left = _coconut.unmatched  #96 (line in Coconut source)
            place = _coconut.unmatched  #96 (line in Coconut source)
            before = _coconut.unmatched  #96 (line in Coconut source)
            shift = _coconut.unmatched  #96 (line in Coconut source)
            left = _coconut.unmatched  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((place, before, shift, left))', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #96 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 4)):  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((place, before, shift, left))', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)
        _coconut_match_set_name_place = _coconut_match_temp_2[0]  #96 (line in Coconut source)
        _coconut_match_set_name_before = _coconut_match_temp_2[1]  #96 (line in Coconut source)
        _coconut_match_set_name_shift = _coconut_match_temp_2[2]  #96 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_temp_2[3]  #96 (line in Coconut source)
        if _coconut_match_kwargs:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((place, before, shift, left))', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)
        place = _coconut_match_set_name_place  #96 (line in Coconut source)
        before = _coconut_match_set_name_before  #96 (line in Coconut source)
        shift = _coconut_match_set_name_shift  #96 (line in Coconut source)
        left = _coconut_match_set_name_left  #96 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #96 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_run((place, before, shift, left))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)

        if left <= 0:  #97 (line in Coconut source)
            return None  #98 (line in Coconut source)
        pixel = take_bytes(contents, place, 4)  #99 (line in Coconut source)
        if pixel[:3] != b"\x01\x01\x01":  #100 (line in Coconut source)
            return ((pixel, place + 4), (place + 4, pixel, 0, left - 1))  #101 (line in Coconut source)
        times = pixel[3] << shift  #102 (line in Coconut source)
        return (  #103 (line in Coconut source)
            (before * min(times, left), place + 4),  #104 (line in Coconut source)
            (place + 4, before, shift + 8, left - times))  #105 (line in Coconut source)

    if TYPE_CHECKING:  #96 (line in Coconut source)
        @_coconut_match_signature(next_run)  # type: ignore  #96 (line in Coconut source)
        def next_run(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #96 (line in Coconut source)


    runs = list(unfold(next_run, (at, bytes(4), 0, width)))  #108 (line in Coconut source)
    return (b"".join((run for run, _ in runs)), runs[-1][1])  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_old_line)  #93 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def decodeHDR(contents: bytes) -> Either[str, Image[PixelRGBF]]:  #112 (line in Coconut source)
    """
    decodeHDR :: ByteString -> Either String DynamicImage
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(decodeHDRWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHDR)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def decodeHDRWithMetadata(  #119 (line in Coconut source)
    contents: bytes  #120 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[Image[PixelRGBF], Metadatas])]:  #121 (line in Coconut source)
    """
    decodeHDRWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHDRWithMetadata)  #119 (line in Coconut source)


def _header(img: Image[PixelRGBF]) -> bytes:  #128 (line in Coconut source)
    if img.pixelType is not PixelRGBF:  #129 (line in Coconut source)
        raise TypeError(  #130 (line in Coconut source)
            f"HDR files can't have {img.pixelType.__name__}s (convertImage changes their type)")  #131 (line in Coconut source)
    return b"#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n" % (  #133 (line in Coconut source)
        img.imageHeight, img.imageWidth)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #128 (line in Coconut source)


def _packed(img: Image[PixelRGBF]) -> bytes:  #138 (line in Coconut source)
    """The four bytes of each pixel."""  #139 (line in Coconut source)

    def packed(r: float, g: float, b: float) -> (_coconut.typing.Tuple[int, int, int, int]):  #141 (line in Coconut source)
        most = max(r, g, b)  #142 (line in Coconut source)
        if most <= 1e-32:  #143 (line in Coconut source)
            return (0, 0, 0, 0)  #144 (line in Coconut source)
        part, exponent = frexp(most)  #145 (line in Coconut source)
        scale = part * 256 / most  #146 (line in Coconut source)
        return (  #147 (line in Coconut source)
            int(max(0, r) * scale),  #148 (line in Coconut source)
            int(max(0, g) * scale),  #149 (line in Coconut source)
            int(max(0, b) * scale),  #150 (line in Coconut source)
            exponent + 128)  #151 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(packed, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "int": lambda: int})  #141 (line in Coconut source)


    return bytes(  #154 (line in Coconut source)
        flatten(  #155 (line in Coconut source)
            map(packed, img.imageData[0::3], img.imageData[1::3], img.imageData[2::3])))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_packed)  #138 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def encodeHDR(img: Image[PixelRGBF]) -> bytes:  #161 (line in Coconut source)
    """
    encodeHDR :: Image PixelRGBF -> ByteString
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(encodeRawHDR)(img)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeHDR)  #161 (line in Coconut source)


def encodeRawHDR(img: Image[PixelRGBF]) -> bytes:  #168 (line in Coconut source)
    """
    encodeRawHDR :: Image PixelRGBF -> ByteString
    """  #171 (line in Coconut source)
    return _header(img) + _packed(img)  #172 (line in Coconut source)


# at least four of the same byte, or bytes that aren't the start of that many
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeRawHDR)  #168 (line in Coconut source)


_RUNS = re.compile(br"(.)\1{3,126}|(?:(?!(.)\2{3}).){1,127}", re.DOTALL)  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def encodeRLENewStyleHDR(img: Image[PixelRGBF]) -> bytes:  #179 (line in Coconut source)
    """
    encodeRLENewStyleHDR :: Image PixelRGBF -> ByteString
    -- compressed
    """  #183 (line in Coconut source)
    width = img.imageWidth  #184 (line in Coconut source)
    if not 8 <= width < 32768:  #185 (line in Coconut source)
        return _coconut_tail_call_of(encodeRawHDR)(img)  #186 (line in Coconut source)
    pixels = _packed(img)  #187 (line in Coconut source)

    def squeezed(run: T.Match[bytes]) -> bytes:  #189 (line in Coconut source)
        return (bytes([128 | len(run[0]), run[0][0]])  #190 (line in Coconut source)
            if run[1] is not None  #191 (line in Coconut source)
            else bytes([len(run[0]),]) + run[0])  #192 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(squeezed, None, lambda: {"T": lambda: T, "bytes": lambda: bytes})  #189 (line in Coconut source)


    def line(y: int) -> bytes:  #195 (line in Coconut source)
        inside = pixels[y * width * 4:(y + 1) * width * 4]  #196 (line in Coconut source)
        return (  #197 (line in Coconut source)
            b"\x02\x02"  #198 (line in Coconut source)
            + width.to_bytes(2, "big")  #199 (line in Coconut source)
            + b"".join((_RUNS.sub(squeezed, inside[i::4]) for i in range(4))))  #200 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(line, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #195 (line in Coconut source)


    return _header(img) + b"".join(map(line, range(img.imageHeight)))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeRLENewStyleHDR)  #179 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def writeHDR(path: str, img: Image[PixelRGBF]) -> IO[Unit]:  #206 (line in Coconut source)
    """
    writeHDR :: FilePath -> Image PixelRGBF -> IO ()
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeHDR(img))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeHDR)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def writeRLENewStyleHDR(path: str, img: Image[PixelRGBF]) -> IO[Unit]:  #213 (line in Coconut source)
    """
    writeRLENewStyleHDR :: FilePath -> Image PixelRGBF -> IO ()
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeRLENewStyleHDR(img))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeRLENewStyleHDR)  #213 (line in Coconut source)


__all__ = [  #220 (line in Coconut source)
    "decodeHDR",  #221 (line in Coconut source)
    "decodeHDRWithMetadata",  #222 (line in Coconut source)
    "encodeHDR",  #223 (line in Coconut source)
    "encodeRawHDR",  #224 (line in Coconut source)
    "encodeRLENewStyleHDR",  #225 (line in Coconut source)
    "writeHDR",  #226 (line in Coconut source)
    "writeRLENewStyleHDR"]  #227 (line in Coconut source)
