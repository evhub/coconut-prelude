#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc5cefca5

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Codec/Picture/Directory.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Codec.Picture.Directory: lists of tags with their values, which are what TIFF files and Exif metadata are made of."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)
from struct import calcsize  #4 (line in Coconut source)
from struct import pack  #4 (line in Coconut source)
from struct import unpack_from  #4 (line in Coconut source)

from prelude.base.classes import mappend  #6 (line in Coconut source)
from prelude.Codec.Picture.Internal import ImageError  #7 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Author  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Copyright  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Description  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata import dotsPerCentiMeterToDotPerInch  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata import DpiX  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata import DpiY  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Exif  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata import extractExifMetas  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Software  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Title  #8 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifData  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifIFD  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifLong  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifLongs  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifNone  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifRational  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifShort  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifShorts  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifSignedRational  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifString  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifTag  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifUndefined  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import isInIFD0  #21 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import tagOfWord16  #21 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    Entries = _coconut.TypeAliasType("Entries", 'T.Mapping[int, ExifData]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    Entries = _coconut_type_alias('Entries', 'T.Mapping[int, ExifData]', _coconut.globals())  #38 (line in Coconut source)


# struct's names for the types of values, by TIFF's numbers for them
_CODES: T.Mapping[int, str] = frozendict({  #41 (line in Coconut source)
    1: "B", 2: "s", 3: "H", 4: "I", 5: "II", 6: "b", 7: "s", 8: "h", 9: "i", 10: "ii", 11: "f", 12: "d"})  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


def read_header(contents: bytes) -> (_coconut.typing.Tuple[str, int]):  #46 (line in Coconut source)
    """The order of the bytes, as struct writes it, and where the first directory is."""  #47 (line in Coconut source)
    order = {b"II": "<", b"MM": ">"}.get(contents[:2])  #48 (line in Coconut source)
    if order is None or unpack_from(order + "H", contents, 2)[0] != 42:  #49 (line in Coconut source)
        raise ImageError("Invalid TIFF magic number")  #50 (line in Coconut source)
    return (order, unpack_from(order + "I", contents, 4)[0])  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_header)  #46 (line in Coconut source)


def read_directory(order: str, contents: bytes, at: int) -> Entries:  #54 (line in Coconut source)
    """The entries of a directory."""  #55 (line in Coconut source)
    total = unpack_from(order + "H", contents, at)[0]  #56 (line in Coconut source)
    fields = (  #57 (line in Coconut source)
        unpack_from(order + "HHI", contents, start) + (start,) for start in range(at + 2, at + 2 + 12 * total, 12))  #58 (line in Coconut source)
    return {tagOfWord16(tag): _value(order, contents, tag, kind, size, start + 8) for tag, kind, size, start in fields}  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_directory)  #54 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _value(order: str, contents: bytes, tag: int, kind: int, total: int, at: int) -> ExifData:  #63 (line in Coconut source)
    if kind not in _CODES:  #64 (line in Coconut source)
        raise ImageError("Invalid TIF directory type")  #65 (line in Coconut source)
    code = _CODES[kind]  #66 (line in Coconut source)
    size = total * calcsize("=" + code)  #67 (line in Coconut source)
# (what fits in four bytes is where the offset would be)
    start = at if size <= 4 else unpack_from(order + "I", contents, at)[0]  #69 (line in Coconut source)
    if start + size > len(contents):  #70 (line in Coconut source)
        return _coconut_tail_call_of(ExifNone)()  #71 (line in Coconut source)
    if tag == ExifTag.TagExifOffset:  #72 (line in Coconut source)
        return _coconut_tail_call_of(ExifIFD)(list(read_directory(order, contents, unpack_from(order + "I", contents, at)[0]).items()))  #73 (line in Coconut source)
    values = lambda: unpack_from(f"{order}{total * len(code)}{code[0]}", contents, start)  #74 (line in Coconut source)
    _coconut_case_match_to_0 = (kind, total)  #75 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #76 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 2):  #76 (line in Coconut source)
        _coconut_case_match_check_0 = True  #76 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #76 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (2, _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
        return _coconut_tail_call_of(ExifString)(contents[start:start + size].rstrip(b"\0"))  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
        if not TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #78 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #78 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #78 (line in Coconut source)
                _coconut_case_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_case_match_check_0:  #78 (line in Coconut source)
                _coconut_case_match_check_0 = False  #78 (line in Coconut source)
                if not _coconut_case_match_check_0:  #78 (line in Coconut source)
                    if _coconut_match_temp_0 == 1:  #78 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #78 (line in Coconut source)

                if not _coconut_case_match_check_0:  #78 (line in Coconut source)
                    if _coconut_match_temp_0 == 7:  #78 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #78 (line in Coconut source)


            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #78 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (1 or 7, _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
            return _coconut_tail_call_of(ExifUndefined)(contents[start:start + size])  #79 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 3) and (_coconut_case_match_to_0[1] == 1):  #80 (line in Coconut source)
                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #80 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (3, 1):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
            return _coconut_tail_call_of(ExifShort)(*values())  #81 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #82 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #82 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 3):  #82 (line in Coconut source)
                _coconut_case_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #82 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (3, _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
            return _coconut_tail_call_of(ExifShorts)(values())  #83 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 4) and (_coconut_case_match_to_0[1] == 1):  #84 (line in Coconut source)
                _coconut_case_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #84 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (4, 1):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
            return _coconut_tail_call_of(ExifLong)(*values())  #85 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #86 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #86 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 4):  #86 (line in Coconut source)
                _coconut_case_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #86 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (4, _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
            return _coconut_tail_call_of(ExifLongs)(values())  #87 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #88 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #88 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 5) and (_coconut_case_match_to_0[1] == 1):  #88 (line in Coconut source)
                _coconut_case_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #88 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (5, 1):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #88 (line in Coconut source)
            return _coconut_tail_call_of(ExifRational)(*values())  #89 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #90 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #90 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 10) and (_coconut_case_match_to_0[1] == 1):  #90 (line in Coconut source)
                _coconut_case_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #90 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (10, 1):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #90 (line in Coconut source)
            return _coconut_tail_call_of(ExifSignedRational)(*values())  #91 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #92 (line in Coconut source)
        return _coconut_tail_call_of(ExifNone)()  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #63 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    def _written(value: ExifData) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int, bytes])]:  #96 (line in Coconut source)
        """The type of a value, how many there are, and their bytes."""  #96 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #96 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(ExifString, 1)[0] or ExifString) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifUndefined, 1)[0] or ExifUndefined) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifShort, 1)[0] or ExifShort) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifShorts, 1)[0] or ExifShorts) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifLong, 1)[0] or ExifLong) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifLongs, 1)[0] or ExifLongs) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifRational, 2)[0] or ExifRational) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifSignedRational, 2)[0] or ExifSignedRational) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifNone, 0)[0] or ExifNone) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifIFD, 1)[0] or ExifIFD):  #96 (line in Coconut source)
                pass  #96 (line in Coconut source)
            else:  #96 (line in Coconut source)
                _coconut.match_must_be_total(value)  #96 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ExifString, 'ExifString', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ExifUndefined, 'ExifUndefined', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ExifShort, 'ExifShort', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ExifShorts, 'ExifShorts', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ExifLong, 'ExifLong', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ExifLongs, 'ExifLongs', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ExifRational, 'ExifRational', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ExifSignedRational, 'ExifSignedRational', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ExifNone, 'ExifNone', 0)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ExifIFD, 'ExifIFD', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        if _coconut.isinstance(value, ExifString):  #99 (line in Coconut source)
            text = _coconut.fields_of(ExifString)(value)[0]  #99 (line in Coconut source)
            return (2, len(text) + 1, text + b"\0")  #99 (line in Coconut source)
        if _coconut.isinstance(value, ExifUndefined):  #100 (line in Coconut source)
            contents = _coconut.fields_of(ExifUndefined)(value)[0]  #100 (line in Coconut source)
            return (7, len(contents), contents)  #100 (line in Coconut source)
        if _coconut.isinstance(value, ExifShort):  #101 (line in Coconut source)
            _coconut_case_n_0 = _coconut.fields_of(ExifShort)(value)[0]  #101 (line in Coconut source)
            return (3, 1, pack("<H", _coconut_case_n_0))  #101 (line in Coconut source)
        if _coconut.isinstance(value, ExifShorts):  #102 (line in Coconut source)
            _coconut_case_ns_0 = _coconut.fields_of(ExifShorts)(value)[0]  #102 (line in Coconut source)
            return (3, len(_coconut_case_ns_0), pack(f"<{len(_coconut_case_ns_0)}H", *_coconut_case_ns_0))  #102 (line in Coconut source)
        if _coconut.isinstance(value, ExifLong):  #103 (line in Coconut source)
            _coconut_case_n_1 = _coconut.fields_of(ExifLong)(value)[0]  #103 (line in Coconut source)
            return (4, 1, pack("<I", _coconut_case_n_1))  #103 (line in Coconut source)
        if _coconut.isinstance(value, ExifLongs):  #104 (line in Coconut source)
            _coconut_case_ns_1 = _coconut.fields_of(ExifLongs)(value)[0]  #104 (line in Coconut source)
            return (4, len(_coconut_case_ns_1), pack(f"<{len(_coconut_case_ns_1)}I", *_coconut_case_ns_1))  #104 (line in Coconut source)
        if _coconut.isinstance(value, ExifRational):  #105 (line in Coconut source)
            _coconut_case_over_0 = _coconut.fields_of(ExifRational)(value)[0]  #105 (line in Coconut source)
            _coconut_case_under_0 = _coconut.fields_of(ExifRational)(value)[1]  #105 (line in Coconut source)
            return (5, 1, pack("<II", _coconut_case_over_0, _coconut_case_under_0))  #105 (line in Coconut source)
        if _coconut.isinstance(value, ExifSignedRational):  #106 (line in Coconut source)
            _coconut_case_over_1 = _coconut.fields_of(ExifSignedRational)(value)[0]  #106 (line in Coconut source)
            _coconut_case_under_1 = _coconut.fields_of(ExifSignedRational)(value)[1]  #106 (line in Coconut source)
            return (10, 1, pack("<ii", _coconut_case_over_1, _coconut_case_under_1))  #106 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ExifNone, _coconut.typing.cast(ExifNone, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_0):  #107 (line in Coconut source)
            return None  #107 (line in Coconut source)
        if _coconut.isinstance(value, ExifIFD):  #108 (line in Coconut source)
            return None  #108 (line in Coconut source)


        raise _coconut.NotImplementedError  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'ExifData', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int, bytes])]'})  #96 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """The type of a value, how many there are, and their bytes."""  #96 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, ExifString):  #99 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, ExifString, 'ExifString', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_2[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                text = _coconut_match_set_name_text  #99 (line in Coconut source)

                return (2, len(text) + 1, text + b"\0")  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ExifUndefined):  #100 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, ExifUndefined, 'ExifUndefined', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_4[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #100 (line in Coconut source)

                return (7, len(contents), contents)  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, ExifShort):  #101 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, ExifShort, 'ExifShort', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_6[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                n = _coconut_match_set_name_n  #101 (line in Coconut source)

                return (3, 1, pack("<H", n))  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ExifShorts):  #102 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, ExifShorts, 'ExifShorts', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_ns = _coconut_match_temp_8[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #102 (line in Coconut source)

                return (3, len(ns), pack(f"<{len(ns)}H", *ns))  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, ExifLong):  #103 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, ExifLong, 'ExifLong', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_10[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                n = _coconut_match_set_name_n  #103 (line in Coconut source)

                return (4, 1, pack("<I", n))  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, ExifLongs):  #104 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, ExifLongs, 'ExifLongs', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_ns = _coconut_match_temp_12[0]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #104 (line in Coconut source)

                return (4, len(ns), pack(f"<{len(ns)}I", *ns))  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, ExifRational):  #105 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, ExifRational, 'ExifRational', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_over = _coconut_match_temp_14[0]  #105 (line in Coconut source)
                        _coconut_match_set_name_under = _coconut_match_temp_14[1]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                over = _coconut_match_set_name_over  #105 (line in Coconut source)
                under = _coconut_match_set_name_under  #105 (line in Coconut source)

                return (5, 1, pack("<II", over, under))  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, ExifSignedRational):  #106 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, ExifSignedRational, 'ExifSignedRational', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_over = _coconut_match_temp_16[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_under = _coconut_match_temp_16[1]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                over = _coconut_match_set_name_over  #106 (line in Coconut source)
                under = _coconut_match_set_name_under  #106 (line in Coconut source)

                return (10, 1, pack("<ii", over, under))  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, ExifNone):  #107 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, ExifNone, 'ExifNone', 0)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)

                return None  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, ExifIFD):  #108 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, ExifIFD, 'ExifIFD', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)

                return None  #108 (line in Coconut source)



        if _coconut_match_check_0 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written:', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




def write_directory(entries: Entries, at: int) -> bytes:  #111 (line in Coconut source)
    """A little-endian directory, which has to be at that position, and then its longer values."""  #112 (line in Coconut source)
    fields = [(tag, _written(value), value) for tag, value in sorted(entries.items())]  #113 (line in Coconut source)
    kept = [(tag, found, value) for tag, found, value in fields if found is not None or (isinstance)(value, ExifIFD)]  #114 (line in Coconut source)

    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #116 (line in Coconut source)
    def place(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #116 (line in Coconut source)
        """An entry, the bytes that go after the directory for it, and where what's after them goes."""  #117 (line in Coconut source)
        _coconut_match_check_1 = False  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_match_set_name_extra = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_sentinel  #116 (line in Coconut source)
            extra = _coconut_sentinel  #116 (line in Coconut source)
            start = _coconut_sentinel  #116 (line in Coconut source)
            tag = _coconut_sentinel  #116 (line in Coconut source)
            found = _coconut_sentinel  #116 (line in Coconut source)
            value = _coconut_sentinel  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        if _coconut_match_args_len == 2:  #116 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_args[0]  #116 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_args[1]  #116 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 3) and ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 3):  #116 (line in Coconut source)
                _coconut_match_set_name_extra = _coconut_match_temp_21[1]  #116 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_21[2]  #116 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_22[0]  #116 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_22[1]  #116 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_22[2]  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_1 = True  #116 (line in Coconut source)
        if _coconut_match_check_1:  #116 (line in Coconut source)
            extra = _coconut_match_set_name_extra  #116 (line in Coconut source)
            start = _coconut_match_set_name_start  #116 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #116 (line in Coconut source)
            found = _coconut_match_set_name_found  #116 (line in Coconut source)
            value = _coconut_match_set_name_value  #116 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #116 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def place((_, extra, start), (tag, found, value)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)
        if _coconut_match_check_1 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('def place((_, extra, start), (tag, found, value)):', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)


        if (isinstance)(value, ExifIFD):  #118 (line in Coconut source)
            inner = write_directory(dict(value.entries), start)  #119 (line in Coconut source)
            return (pack("<HHII", tag, 4, 1, start), inner, start + len(inner))  #120 (line in Coconut source)
        kind, total, contents = found  #121 (line in Coconut source)
        if len(contents) <= 4:  #122 (line in Coconut source)
            return (pack("<HHI", tag, kind, total) + contents.ljust(4, b"\0"), b"", start)  #123 (line in Coconut source)
        even = contents + bytes(len(contents) % 2)  #124 (line in Coconut source)
        return (pack("<HHII", tag, kind, total, start), even, start + len(even))  #125 (line in Coconut source)

    if TYPE_CHECKING:  #116 (line in Coconut source)
        @_coconut_match_signature(place)  # type: ignore  #116 (line in Coconut source)
        def place(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #116 (line in Coconut source)


    placed = (list)(scan(place, kept, (b"", b"", at + 6 + 12 * len(kept))))  #127 (line in Coconut source)
    return b"".join([  #128 (line in Coconut source)
        pack("<H", len(kept)), *(entry for entry, _, _ in placed), bytes(4), *(extra for _, extra, _ in placed)])  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write_directory)  #111 (line in Coconut source)


_TEXTS: T.Mapping[int, T.Any] = frozendict({  #133 (line in Coconut source)
    ExifTag.TagArtist: Author(),  #134 (line in Coconut source)
    ExifTag.TagCopyright: Copyright(),  #135 (line in Coconut source)
    ExifTag.TagDocumentName: Title(),  #136 (line in Coconut source)
    ExifTag.TagImageDescription: Description(),  #137 (line in Coconut source)
    ExifTag.TagSoftware: Software()})  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)
_KEPT = {ExifTag.TagModel, ExifTag.TagMake, ExifTag.TagOrientation}  #140 (line in Coconut source)


def metadata_of(entries: Entries) -> Metadatas:  #143 (line in Coconut source)
    """What a directory says that isn't about how the image is stored."""  #144 (line in Coconut source)
    return reduce(mappend, starmap(_metadata_in, entries.items()), _resolution(entries))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metadata_of)  #143 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def _metadata_in(tag: int, value: ExifData) -> Metadatas:  #148 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, ExifString, 'ExifString', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, ExifIFD, 'ExifIFD', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        if _coconut.isinstance(value, ExifString):  #150 (line in Coconut source)
            text = _coconut.fields_of(ExifString)(value)[0]  #150 (line in Coconut source)
            if tag in _TEXTS:  #150 (line in Coconut source)
                return Metadatas({_TEXTS[tag]: text.decode("latin-1")})  #150 (line in Coconut source)
        if _coconut.isinstance(value, ExifIFD) and _coconut.bool():  #151 (line in Coconut source)
            entries = _coconut.fields_of(ExifIFD)(value)[0]  #151 (line in Coconut source)
            return Metadatas({Exif(tag): value for tag, value in entries})  #151 (line in Coconut source)
        _coconut_case_value_0 = _coconut_sentinel  #152 (line in Coconut source)
        if tag in _KEPT or not (isinstance)(tag, ExifTag):  #152 (line in Coconut source)
            return Metadatas({Exif(tag): _coconut_case_value_0})  #152 (line in Coconut source)
        return Metadatas()  #153 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 tag, value', {"tag": 'int', "value": 'ExifData', "return": 'Metadatas'})  #149 (line in Coconut source)
    def _metadata_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_2:  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tag" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, ExifString):  #150 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, ExifString, 'ExifString', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_24[0]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #150 (line in Coconut source)
                text = _coconut_match_set_name_text  #150 (line in Coconut source)
                if tag in _TEXTS:  #150 (line in Coconut source)

                    return _coconut_tail_call_of(Metadatas)({_TEXTS[tag]: text.decode("latin-1")})  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    _coconut_match_check_2 = False  #150 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            if _coconut_match_args_len == 2:  #151 (line in Coconut source)
                if _coconut_match_args[0] == ExifTag.TagExifOffset:  #151 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1]  #151 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, ExifIFD):  #151 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, ExifIFD, 'ExifIFD', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #151 (line in Coconut source)
                            _coconut_match_set_name_entries = _coconut_match_temp_26[0]  #151 (line in Coconut source)
                            if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #151 (line in Coconut source)

                return _coconut_tail_call_of(Metadatas)({Exif(tag): value for tag, value in entries})  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tag" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tag")  #152 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #152 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_27  #152 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_28  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #152 (line in Coconut source)
                value = _coconut_match_set_name_value  #152 (line in Coconut source)
                if tag in _KEPT or not (isinstance)(tag, ExifTag):  #152 (line in Coconut source)

                    return _coconut_tail_call_of(Metadatas)({Exif(tag): value})  #152 (line in Coconut source)
                else:  #152 (line in Coconut source)
                    _coconut_match_check_2 = False  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 2:  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)

                return _coconut_tail_call_of(Metadatas)()  #153 (line in Coconut source)



        if _coconut_match_check_2 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _metadata_in:', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




@_coconut_tco  #156 (line in Coconut source)
def _resolution(entries: Entries) -> Metadatas:  #156 (line in Coconut source)
    unit = entries.get(ExifTag.TagResolutionUnit)  #157 (line in Coconut source)
    if unit not in (ExifShort(2), ExifShort(3)):  #158 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)()  #159 (line in Coconut source)
    to_dpi = dotsPerCentiMeterToDotPerInch if unit == ExifShort(3) else ident  #160 (line in Coconut source)
    found = (  #161 (line in Coconut source)
        (key, entries.get(tag)) for key, tag in ((DpiX(), ExifTag.TagXResolution), (DpiY(), ExifTag.TagYResolution)))  #162 (line in Coconut source)
    return _coconut_tail_call_of(Metadatas)({  #164 (line in Coconut source)
            key: to_dpi(value.over // value.under)  #166 (line in Coconut source)
            for key, value in found  #167 (line in Coconut source)
            if (isinstance)(value, ExifRational) and value.under})  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolution)  #156 (line in Coconut source)


def entries_of(metas: Metadatas) -> Entries:  #173 (line in Coconut source)
    """metadata_of in reverse."""  #174 (line in Coconut source)
    exif = extractExifMetas(metas)  #175 (line in Coconut source)
    inside = [(tag, value) for tag, value in exif if not isInIFD0(tag)]  #176 (line in Coconut source)
    return {  #177 (line in Coconut source)
        **{tag: ExifString(metas[key].encode("latin-1", "replace")) for tag, key in _TEXTS.items() if key in metas},  #178 (line in Coconut source)
        **{tag: value for tag, value in exif if isInIFD0(tag)},  #179 (line in Coconut source)
        **({ExifTag.TagExifOffset: ExifIFD(inside)} if inside else {})}  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entries_of)  #173 (line in Coconut source)


def dpi_entries(metas: Metadatas) -> Entries:  #184 (line in Coconut source)
    """The resolution, which metadata_of finds."""  #185 (line in Coconut source)
    found = [  #186 (line in Coconut source)
        (tag, metas[key])  #187 (line in Coconut source)
        for tag, key in ((ExifTag.TagXResolution, DpiX()), (ExifTag.TagYResolution, DpiY()))  #188 (line in Coconut source)
        if key in metas]  #189 (line in Coconut source)
    return {  #191 (line in Coconut source)
        **{tag: ExifRational(dpi, 1) for tag, dpi in found},  #192 (line in Coconut source)
        **({ExifTag.TagResolutionUnit: ExifShort(2)} if found else {})}  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dpi_entries)  #184 (line in Coconut source)


__all__ = [  #197 (line in Coconut source)
    "Entries",  #198 (line in Coconut source)
    "read_header",  #199 (line in Coconut source)
    "read_directory",  #200 (line in Coconut source)
    "write_directory",  #201 (line in Coconut source)
    "metadata_of",  #202 (line in Coconut source)
    "entries_of",  #203 (line in Coconut source)
    "dpi_entries"]  #204 (line in Coconut source)
