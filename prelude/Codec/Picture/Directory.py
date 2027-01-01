#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeee1ed03

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Codec/Picture/Directory.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Codec.Picture.Directory: lists of tags with their values, which are what TIFF files and Exif metadata are made of."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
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
    1: "B",  #42 (line in Coconut source)
    2: "s",  #43 (line in Coconut source)
    3: "H",  #44 (line in Coconut source)
    4: "I",  #45 (line in Coconut source)
    5: "II",  #46 (line in Coconut source)
    6: "b",  #47 (line in Coconut source)
    7: "s",  #48 (line in Coconut source)
    8: "h",  #49 (line in Coconut source)
    9: "i",  #50 (line in Coconut source)
    10: "ii",  #51 (line in Coconut source)
    11: "f",  #52 (line in Coconut source)
    12: "d"})  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


def read_header(contents: bytes) -> (_coconut.typing.Tuple[str, int]):  #57 (line in Coconut source)
    """The order of the bytes, as struct writes it, and where the first directory is."""  #58 (line in Coconut source)
    order = {b"II": "<", b"MM": ">"}.get(contents[:2])  #59 (line in Coconut source)
    if order is None or unpack_from(order + "H", contents, 2)[0] != 42:  #60 (line in Coconut source)
        raise ImageError("Invalid TIFF magic number")  #61 (line in Coconut source)
    return (order, unpack_from(order + "I", contents, 4)[0])  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_header)  #57 (line in Coconut source)


def read_directory(order: str, contents: bytes, at: int) -> Entries:  #65 (line in Coconut source)
    """The entries of a directory."""  #66 (line in Coconut source)
    total = unpack_from(order + "H", contents, at)[0]  #67 (line in Coconut source)
    fields = (  #68 (line in Coconut source)
        unpack_from(order + "HHI", contents, start) + (start,)  #69 (line in Coconut source)
        for start in range(at + 2, at + 2 + 12 * total, 12))  #70 (line in Coconut source)
    return {  #72 (line in Coconut source)
        tagOfWord16(tag): _value(order, contents, tag, kind, size, start + 8)  #73 (line in Coconut source)
        for tag, kind, size, start in fields}  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_directory)  #65 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _value(  #78 (line in Coconut source)
    order: str,  #79 (line in Coconut source)
    contents: bytes,  #80 (line in Coconut source)
    tag: int,  #81 (line in Coconut source)
    kind: int,  #82 (line in Coconut source)
    total: int,  #83 (line in Coconut source)
    at: int  #84 (line in Coconut source)
    ) -> ExifData:  #85 (line in Coconut source)
    if kind not in _CODES:  #86 (line in Coconut source)
        raise ImageError("Invalid TIF directory type")  #87 (line in Coconut source)
    code = _CODES[kind]  #88 (line in Coconut source)
    size = total * calcsize("=" + code)  #89 (line in Coconut source)
    # (what fits in four bytes is where the offset would be)
    start = at if size <= 4 else unpack_from(order + "I", contents, at)[0]  #91 (line in Coconut source)
    if start + size > len(contents):  #92 (line in Coconut source)
        return _coconut_tail_call_of(ExifNone)()  #93 (line in Coconut source)
    if tag == ExifTag.TagExifOffset:  #94 (line in Coconut source)
        return _coconut_tail_call_of(ExifIFD)(  #95 (line in Coconut source)
            list(  #96 (line in Coconut source)
                read_directory(  #97 (line in Coconut source)
                    order, contents, unpack_from(order + "I", contents, at)[0]  #98 (line in Coconut source)
                ).items()))  #99 (line in Coconut source)
    values = lambda: unpack_from(f"{order}{total * len(code)}{code[0]}", contents, start)  #102 (line in Coconut source)
    _coconut_case_match_to_0 = (kind, total)  #103 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #104 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #104 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #104 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 2):  #104 (line in Coconut source)
            _coconut_case_match_check_0 = True  #104 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #104 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (2, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
        return _coconut_tail_call_of(ExifString)(contents[start:start + size].rstrip(b"\0"))  #105 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #106 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut.unmatched  #106 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #106 (line in Coconut source)
                _coconut_case_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_case_match_check_0:  #106 (line in Coconut source)
                _coconut_case_match_check_0 = False  #106 (line in Coconut source)
                if not _coconut_case_match_check_0:  #106 (line in Coconut source)
                    if _coconut_match_temp_0 == 1:  #106 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #106 (line in Coconut source)

                if not _coconut_case_match_check_0:  #106 (line in Coconut source)
                    if _coconut_match_temp_0 == 7:  #106 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #106 (line in Coconut source)

            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #106 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (1 or 7, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
            return _coconut_tail_call_of(ExifUndefined)(contents[start:start + size])  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #108 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 3) and (_coconut_case_match_to_0[1] == 1):  #108 (line in Coconut source)
                _coconut_case_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #108 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (3, 1)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
            return _coconut_tail_call_of(ExifShort)(*values())  #109 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #110 (line in Coconut source)
                assert _coconut_case_match_to_0[1] not in (1,)  #110 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #110 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #110 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 3):  #110 (line in Coconut source)
                _coconut_case_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #110 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (3, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
            return _coconut_tail_call_of(ExifShorts)(values())  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #112 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 4) and (_coconut_case_match_to_0[1] == 1):  #112 (line in Coconut source)
                _coconut_case_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #112 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (4, 1)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
            return _coconut_tail_call_of(ExifLong)(*values())  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
                assert _coconut_case_match_to_0[1] not in (1,)  #114 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #114 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #114 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 4):  #114 (line in Coconut source)
                _coconut_case_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #114 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (4, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
            return _coconut_tail_call_of(ExifLongs)(values())  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #116 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #116 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 5) and (_coconut_case_match_to_0[1] == 1):  #116 (line in Coconut source)
                _coconut_case_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #116 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (5, 1)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
            return _coconut_tail_call_of(ExifRational)(*values())  #117 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #118 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 10) and (_coconut_case_match_to_0[1] == 1):  #118 (line in Coconut source)
                _coconut_case_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #118 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (10, 1)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
            return _coconut_tail_call_of(ExifSignedRational)(*values())  #119 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #120 (line in Coconut source)
        return _coconut_tail_call_of(ExifNone)()  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #78 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    def _written(value: ExifData) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int, bytes])]:  #124 (line in Coconut source)
        """The type of a value, how many there are, and their bytes."""  #124 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #124 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(ExifString, 1)[0] or ExifString) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifUndefined, 1)[0] or ExifUndefined) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifShort, 1)[0] or ExifShort) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifShorts, 1)[0] or ExifShorts) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifLong, 1)[0] or ExifLong) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifLongs, 1)[0] or ExifLongs) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifRational, 2)[0] or ExifRational) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifSignedRational, 2)[0] or ExifSignedRational) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifNone, 0)[0] or ExifNone) or _coconut.isinstance(value, _coconut.unhandled_data_type(ExifIFD, 1)[0] or ExifIFD):  #124 (line in Coconut source)
                pass  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                _coconut.match_must_be_total(value)  #124 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ExifString, 'ExifString', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ExifUndefined, 'ExifUndefined', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ExifShort, 'ExifShort', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ExifShorts, 'ExifShorts', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ExifLong, 'ExifLong', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ExifLongs, 'ExifLongs', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ExifRational, 'ExifRational', 2)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ExifSignedRational, 'ExifSignedRational', 2)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ExifNone, 'ExifNone', 0)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ExifIFD, 'ExifIFD', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        if _coconut.isinstance(value, ExifString):  #127 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(ExifString)(value))[0]  #127 (line in Coconut source)
            return (2, len(text) + 1, text + b"\0")  #127 (line in Coconut source)
        if _coconut.isinstance(value, ExifUndefined):  #128 (line in Coconut source)
            contents = _coconut.data_fields_tuple(_coconut.fields_of(ExifUndefined)(value))[0]  #128 (line in Coconut source)
            return (7, len(contents), contents)  #128 (line in Coconut source)
        if _coconut.isinstance(value, ExifShort):  #129 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(ExifShort)(value))[0]  #129 (line in Coconut source)
            return (3, 1, pack("<H", _coconut_case_n_0))  #129 (line in Coconut source)
        if _coconut.isinstance(value, ExifShorts):  #130 (line in Coconut source)
            _coconut_case_ns_0 = _coconut.data_fields_tuple(_coconut.fields_of(ExifShorts)(value))[0]  #130 (line in Coconut source)
            return (3, len(_coconut_case_ns_0), pack(f"<{len(_coconut_case_ns_0)}H", *_coconut_case_ns_0))  #130 (line in Coconut source)
        if _coconut.isinstance(value, ExifLong):  #131 (line in Coconut source)
            _coconut_case_n_1 = _coconut.data_fields_tuple(_coconut.fields_of(ExifLong)(value))[0]  #131 (line in Coconut source)
            return (4, 1, pack("<I", _coconut_case_n_1))  #131 (line in Coconut source)
        if _coconut.isinstance(value, ExifLongs):  #132 (line in Coconut source)
            _coconut_case_ns_1 = _coconut.data_fields_tuple(_coconut.fields_of(ExifLongs)(value))[0]  #132 (line in Coconut source)
            return (4, len(_coconut_case_ns_1), pack(f"<{len(_coconut_case_ns_1)}I", *_coconut_case_ns_1))  #132 (line in Coconut source)
        if _coconut.isinstance(value, ExifRational):  #133 (line in Coconut source)
            _coconut_case_over_0 = _coconut.data_fields_tuple(_coconut.fields_of(ExifRational)(value))[0]  #133 (line in Coconut source)
            _coconut_case_under_0 = _coconut.data_fields_tuple(_coconut.fields_of(ExifRational)(value))[1]  #133 (line in Coconut source)
            return (5, 1, pack("<II", _coconut_case_over_0, _coconut_case_under_0))  #133 (line in Coconut source)
        if _coconut.isinstance(value, ExifSignedRational):  #134 (line in Coconut source)
            _coconut_case_over_1 = _coconut.data_fields_tuple(_coconut.fields_of(ExifSignedRational)(value))[0]  #134 (line in Coconut source)
            _coconut_case_under_1 = _coconut.data_fields_tuple(_coconut.fields_of(ExifSignedRational)(value))[1]  #134 (line in Coconut source)
            return (10, 1, pack("<ii", _coconut_case_over_1, _coconut_case_under_1))  #134 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ExifNone, _coconut.typing.cast(ExifNone, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #135 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_0):  #135 (line in Coconut source)
            return None  #135 (line in Coconut source)
        if _coconut.isinstance(value, ExifIFD):  #136 (line in Coconut source)
            return None  #136 (line in Coconut source)


        raise _coconut.NotImplementedError  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'ExifData', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int, bytes])]'})  #124 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
        """The type of a value, how many there are, and their bytes."""  #124 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, ExifString if TYPE_CHECKING or _coconut_type(ExifString) is _coconut_type else _coconut_checkable(ExifString)):  #127 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, ExifString, 'ExifString', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_2[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #127 (line in Coconut source)
                        _coconut_match_check_0 = None  #127 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, ExifString, 'ExifString', 1, ())  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                text = _coconut_match_set_name_text  #127 (line in Coconut source)

                return (2, len(text) + 1, text + b"\0")  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ExifUndefined if TYPE_CHECKING or _coconut_type(ExifUndefined) is _coconut_type else _coconut_checkable(ExifUndefined)):  #128 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, ExifUndefined, 'ExifUndefined', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_4[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #128 (line in Coconut source)
                        _coconut_match_check_0 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, ExifUndefined, 'ExifUndefined', 1, ())  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #128 (line in Coconut source)

                return (7, len(contents), contents)  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, ExifShort if TYPE_CHECKING or _coconut_type(ExifShort) is _coconut_type else _coconut_checkable(ExifShort)):  #129 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, ExifShort, 'ExifShort', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_6[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #129 (line in Coconut source)
                        _coconut_match_check_0 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, ExifShort, 'ExifShort', 1, ())  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                n = _coconut_match_set_name_n  #129 (line in Coconut source)

                return (3, 1, pack("<H", n))  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ExifShorts if TYPE_CHECKING or _coconut_type(ExifShorts) is _coconut_type else _coconut_checkable(ExifShorts)):  #130 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, ExifShorts, 'ExifShorts', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_ns = _coconut_match_temp_8[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_0 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #130 (line in Coconut source)
                        _coconut_match_check_0 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, ExifShorts, 'ExifShorts', 1, ())  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #130 (line in Coconut source)

                return (3, len(ns), pack(f"<{len(ns)}H", *ns))  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, ExifLong if TYPE_CHECKING or _coconut_type(ExifLong) is _coconut_type else _coconut_checkable(ExifLong)):  #131 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, ExifLong, 'ExifLong', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_10[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #131 (line in Coconut source)
                        _coconut_match_check_0 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, ExifLong, 'ExifLong', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                n = _coconut_match_set_name_n  #131 (line in Coconut source)

                return (4, 1, pack("<I", n))  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, ExifLongs if TYPE_CHECKING or _coconut_type(ExifLongs) is _coconut_type else _coconut_checkable(ExifLongs)):  #132 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, ExifLongs, 'ExifLongs', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_ns = _coconut_match_temp_12[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_0 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #132 (line in Coconut source)
                        _coconut_match_check_0 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, ExifLongs, 'ExifLongs', 1, ())  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #132 (line in Coconut source)

                return (4, len(ns), pack(f"<{len(ns)}I", *ns))  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, ExifRational if TYPE_CHECKING or _coconut_type(ExifRational) is _coconut_type else _coconut_checkable(ExifRational)):  #133 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, ExifRational, 'ExifRational', 2)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_over = _coconut_match_temp_14[0]  #133 (line in Coconut source)
                        _coconut_match_set_name_under = _coconut_match_temp_14[1]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_0 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #133 (line in Coconut source)
                        _coconut_match_check_0 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, ExifRational, 'ExifRational', 2, ())  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                over = _coconut_match_set_name_over  #133 (line in Coconut source)
                under = _coconut_match_set_name_under  #133 (line in Coconut source)

                return (5, 1, pack("<II", over, under))  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, ExifSignedRational if TYPE_CHECKING or _coconut_type(ExifSignedRational) is _coconut_type else _coconut_checkable(ExifSignedRational)):  #134 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, ExifSignedRational, 'ExifSignedRational', 2)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_over = _coconut_match_temp_16[0]  #134 (line in Coconut source)
                        _coconut_match_set_name_under = _coconut_match_temp_16[1]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_0 = True  #134 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #134 (line in Coconut source)
                        _coconut_match_check_0 = None  #134 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, ExifSignedRational, 'ExifSignedRational', 2, ())  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                over = _coconut_match_set_name_over  #134 (line in Coconut source)
                under = _coconut_match_set_name_under  #134 (line in Coconut source)

                return (10, 1, pack("<ii", over, under))  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, ExifNone if TYPE_CHECKING or _coconut_type(ExifNone) is _coconut_type else _coconut_checkable(ExifNone)):  #135 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, ExifNone, 'ExifNone', 0)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_0 = True  #135 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #135 (line in Coconut source)
                        _coconut_match_check_0 = None  #135 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, ExifNone, 'ExifNone', 0, ())  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)

                return None  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, ExifIFD if TYPE_CHECKING or _coconut_type(ExifIFD) is _coconut_type else _coconut_checkable(ExifIFD)):  #136 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, ExifIFD, 'ExifIFD', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_0 = True  #136 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #136 (line in Coconut source)
                        _coconut_match_check_0 = None  #136 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, ExifIFD, 'ExifIFD', 1, ())  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)

                return None  #136 (line in Coconut source)



        if not _coconut_match_check_0:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #124 (line in Coconut source)




def write_directory(entries: Entries, at: int) -> bytes:  #139 (line in Coconut source)
    """A little-endian directory, which has to be at that position, and then its longer values."""  #140 (line in Coconut source)
    fields = [(tag, _written(value), value) for tag, value in sorted(entries.items())]  #141 (line in Coconut source)
    kept = [  #142 (line in Coconut source)
        (tag, found, value)  #143 (line in Coconut source)
        for tag, found, value in fields  #144 (line in Coconut source)
        if found is not None or (isinstance)(value, ExifIFD)]  #145 (line in Coconut source)

    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #148 (line in Coconut source)
    def place(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #148 (line in Coconut source)
        """An entry, the bytes that go after the directory for it, and where what's after them goes."""  #149 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_match_set_name_extra = _coconut.unmatched  #148 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #148 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut.unmatched  #148 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #148 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #148 (line in Coconut source)
            extra = _coconut.unmatched  #148 (line in Coconut source)
            start = _coconut.unmatched  #148 (line in Coconut source)
            tag = _coconut.unmatched  #148 (line in Coconut source)
            found = _coconut.unmatched  #148 (line in Coconut source)
            value = _coconut.unmatched  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        if not (_coconut_match_args_len == 2):  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('def place((_, extra, start), (tag, found, value))', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_args[0]  #148 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_args[1]  #148 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 3)):  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('def place((_, extra, start), (tag, found, value))', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 3)):  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('def place((_, extra, start), (tag, found, value))', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)
        _coconut_match_set_name_extra = _coconut_match_temp_21[1]  #148 (line in Coconut source)
        _coconut_match_set_name_start = _coconut_match_temp_21[2]  #148 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut_match_temp_22[0]  #148 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_match_temp_22[1]  #148 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_match_temp_22[2]  #148 (line in Coconut source)
        if _coconut_match_kwargs:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('def place((_, extra, start), (tag, found, value))', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)
        extra = _coconut_match_set_name_extra  #148 (line in Coconut source)
        start = _coconut_match_set_name_start  #148 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #148 (line in Coconut source)
        found = _coconut_match_set_name_found  #148 (line in Coconut source)
        value = _coconut_match_set_name_value  #148 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #148 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def place((_, extra, start), (tag, found, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #148 (line in Coconut source)


        if (isinstance)(value, ExifIFD):  #150 (line in Coconut source)
            inner = write_directory(dict(value.entries), start)  #151 (line in Coconut source)
            return (pack("<HHII", tag, 4, 1, start), inner, start + len(inner))  #152 (line in Coconut source)
        kind, total, contents = found  #153 (line in Coconut source)
        if len(contents) <= 4:  #154 (line in Coconut source)
            return (  #155 (line in Coconut source)
                pack("<HHI", tag, kind, total) + contents.ljust(4, b"\0"), b"", start)  #156 (line in Coconut source)
        even = contents + bytes(len(contents) % 2)  #158 (line in Coconut source)
        return (pack("<HHII", tag, kind, total, start), even, start + len(even))  #159 (line in Coconut source)

    if TYPE_CHECKING:  #148 (line in Coconut source)
        @_coconut_match_signature(place)  # type: ignore  #148 (line in Coconut source)
        def place(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #148 (line in Coconut source)


    placed = (list)(scan(place, kept, (b"", b"", at + 6 + 12 * len(kept))))  #161 (line in Coconut source)
    return b"".join([  #162 (line in Coconut source)
        pack("<H", len(kept)),  #163 (line in Coconut source)
        *(entry for entry, _, _ in placed),  #164 (line in Coconut source)
        bytes(4),  #165 (line in Coconut source)
        *(extra for _, extra, _ in placed)])  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write_directory)  #139 (line in Coconut source)


_TEXTS: T.Mapping[int, T.Any] = frozendict({  #170 (line in Coconut source)
    ExifTag.TagArtist: Author(),  #171 (line in Coconut source)
    ExifTag.TagCopyright: Copyright(),  #172 (line in Coconut source)
    ExifTag.TagDocumentName: Title(),  #173 (line in Coconut source)
    ExifTag.TagImageDescription: Description(),  #174 (line in Coconut source)
    ExifTag.TagSoftware: Software()})  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)
_KEPT = {ExifTag.TagModel, ExifTag.TagMake, ExifTag.TagOrientation}  #177 (line in Coconut source)


def metadata_of(entries: Entries) -> Metadatas:  #180 (line in Coconut source)
    """What a directory says that isn't about how the image is stored."""  #181 (line in Coconut source)
    return reduce(mappend, starmap(_metadata_in, entries.items()), _resolution(entries))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metadata_of)  #180 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _metadata_in(tag: int, value: ExifData) -> Metadatas:  #185 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, ExifString, 'ExifString', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, ExifIFD, 'ExifIFD', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        if _coconut.isinstance(value, ExifString):  #187 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(ExifString)(value))[0]  #187 (line in Coconut source)
            if tag in _TEXTS:  #187 (line in Coconut source)
                return Metadatas(  #187 (line in Coconut source)
                    {_TEXTS[tag]: text.decode("latin-1")})  #188 (line in Coconut source)
        if _coconut.isinstance(value  #191 (line in Coconut source)
            , ExifIFD) and _coconut.bool():  #190 (line in Coconut source)
            entries = _coconut.data_fields_tuple(_coconut.fields_of(ExifIFD)(  #190 (line in Coconut source)
                value))[0]  #191 (line in Coconut source)
            return Metadatas(  #190 (line in Coconut source)
                {Exif(tag): value for tag, value in entries})  #191 (line in Coconut source)
        if tag in _KEPT or not (isinstance)(tag, ExifTag):  #196 (line in Coconut source)
            return Metadatas({Exif(tag): value})  #197 (line in Coconut source)
        return Metadatas()  #198 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 tag, value', {"tag": 'int', "value": 'ExifData', "return": 'Metadatas'})  #185 (line in Coconut source)
    def _metadata_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_1:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tag" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, ExifString if TYPE_CHECKING or _coconut_type(ExifString) is _coconut_type else _coconut_checkable(ExifString)):  #187 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, ExifString, 'ExifString', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_24[0]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_1 = True  #187 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #187 (line in Coconut source)
                        _coconut_match_check_1 = None  #187 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, ExifString, 'ExifString', 1, ())  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #187 (line in Coconut source)
                text = _coconut_match_set_name_text  #187 (line in Coconut source)
                if tag in _TEXTS:  #187 (line in Coconut source)

                    return _coconut_tail_call_of(Metadatas)(  #187 (line in Coconut source)
                        {_TEXTS[tag]: text.decode("latin-1")})  #188 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut_match_check_1 = False  #187 (line in Coconut source)

        if not _coconut_match_check_1:  #190 (line in Coconut source)
            if _coconut_match_args_len == 2:  #190 (line in Coconut source)
                if _coconut_match_args[0] == ExifTag.TagExifOffset:  #190 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1]  #190 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, ExifIFD if TYPE_CHECKING or _coconut_type(ExifIFD) is _coconut_type else _coconut_checkable(ExifIFD)):  #190 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, ExifIFD, 'ExifIFD', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #190 (line in Coconut source)
                            _coconut_match_set_name_entries = _coconut_match_temp_26[0]  #190 (line in Coconut source)
                            if not _coconut_match_kwargs:  #190 (line in Coconut source)
                                _coconut_match_check_1 = True  #190 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #190 (line in Coconut source)
                            _coconut_match_check_1 = None  #190 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_25, ExifIFD, 'ExifIFD', 1, ())  #190 (line in Coconut source)
            if _coconut_match_check_1:  #190 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #190 (line in Coconut source)

                return _coconut_tail_call_of(Metadatas)(  #190 (line in Coconut source)
                    {Exif(tag): value for tag, value in entries})  #191 (line in Coconut source)

        if not _coconut_match_check_1:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tag" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tag")  #193 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #193 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_27  #193 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_28  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_1 = True  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #193 (line in Coconut source)
                value = _coconut_match_set_name_value  #193 (line in Coconut source)
                if tag in _KEPT or not (isinstance)(tag, ExifTag):  #196 (line in Coconut source)

                    return _coconut_tail_call_of(Metadatas)({Exif(tag): value})  #197 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut_match_check_1 = False  #193 (line in Coconut source)

        if not _coconut_match_check_1:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2:  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_1 = True  #198 (line in Coconut source)
            if _coconut_match_check_1:  #198 (line in Coconut source)

                return _coconut_tail_call_of(Metadatas)()  #198 (line in Coconut source)



        if not _coconut_match_check_1:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _metadata_in', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #185 (line in Coconut source)




@_coconut_tco  #201 (line in Coconut source)
def _resolution(entries: Entries) -> Metadatas:  #201 (line in Coconut source)
    unit = entries.get(ExifTag.TagResolutionUnit)  #202 (line in Coconut source)
    if unit not in (ExifShort(2), ExifShort(3)):  #203 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)()  #204 (line in Coconut source)
    to_dpi = dotsPerCentiMeterToDotPerInch if unit == ExifShort(3) else ident  #205 (line in Coconut source)
    found = (  #206 (line in Coconut source)
        (key, entries.get(tag))  #207 (line in Coconut source)
        for key,  #208 (line in Coconut source)
        tag in ((DpiX(), ExifTag.TagXResolution), (DpiY(), ExifTag.TagYResolution)))  #209 (line in Coconut source)
    return _coconut_tail_call_of(Metadatas)({  #211 (line in Coconut source)
            key: to_dpi(value.over // value.under)  #213 (line in Coconut source)
            for key, value in found  #214 (line in Coconut source)
            if (isinstance)(value, ExifRational) and value.under})  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolution)  #201 (line in Coconut source)


def entries_of(metas: Metadatas) -> Entries:  #220 (line in Coconut source)
    """metadata_of in reverse."""  #221 (line in Coconut source)
    exif = extractExifMetas(metas)  #222 (line in Coconut source)
    inside = [(tag, value) for tag, value in exif if not isInIFD0(tag)]  #223 (line in Coconut source)
    return {**{  #224 (line in Coconut source)
            tag: ExifString(metas[key].encode("latin-1", "replace"))  #226 (line in Coconut source)
            for tag, key in _TEXTS.items()  #227 (line in Coconut source)
            if key in metas},  #228 (line in Coconut source)
        **{tag: value for tag, value in exif if isInIFD0(tag)},  #230 (line in Coconut source)
        **({ExifTag.TagExifOffset: ExifIFD(inside)} if inside else {})}  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entries_of)  #220 (line in Coconut source)


def dpi_entries(metas: Metadatas) -> Entries:  #235 (line in Coconut source)
    """The resolution, which metadata_of finds."""  #236 (line in Coconut source)
    found = [  #237 (line in Coconut source)
        (tag, metas[key])  #238 (line in Coconut source)
        for tag,  #239 (line in Coconut source)
        key in ((ExifTag.TagXResolution, DpiX()), (ExifTag.TagYResolution, DpiY()))  #240 (line in Coconut source)
        if key in metas]  #241 (line in Coconut source)
    return {  #243 (line in Coconut source)
        **{tag: ExifRational(dpi, 1) for tag, dpi in found},  #244 (line in Coconut source)
        **({ExifTag.TagResolutionUnit: ExifShort(2)} if found else {})}  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dpi_entries)  #235 (line in Coconut source)


__all__ = [  #249 (line in Coconut source)
    "Entries",  #250 (line in Coconut source)
    "read_header",  #251 (line in Coconut source)
    "read_directory",  #252 (line in Coconut source)
    "write_directory",  #253 (line in Coconut source)
    "metadata_of",  #254 (line in Coconut source)
    "entries_of",  #255 (line in Coconut source)
    "dpi_entries"]  #256 (line in Coconut source)
