#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x284846d4

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../../prelude-source/Codec/Picture/Jpg/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.Jpg: JPEG files, baseline or progressive.

    decodeJpeg(contents)  # Right(img), usually of PixelYCbCr8s
    encodeJpegAtQuality(80, convertImage(PixelYCbCr8, img))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import re  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
from struct import error as _StructError  #10 (line in Coconut source)
from struct import pack  #10 (line in Coconut source)
from struct import unpack_from  #10 (line in Coconut source)

from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.Codec.Picture.Directory import dpi_entries  #14 (line in Coconut source)
from prelude.Codec.Picture.Directory import entries_of  #14 (line in Coconut source)
from prelude.Codec.Picture.Directory import metadata_of  #14 (line in Coconut source)
from prelude.Codec.Picture.Directory import read_directory  #14 (line in Coconut source)
from prelude.Codec.Picture.Directory import read_header  #14 (line in Coconut source)
from prelude.Codec.Picture.Directory import write_directory  #14 (line in Coconut source)
from prelude.Codec.Picture.Internal import decoding  #22 (line in Coconut source)
from prelude.Codec.Picture.Internal import ImageError  #22 (line in Coconut source)
from prelude.Codec.Picture.Internal import interleaved  #22 (line in Coconut source)
from prelude.Codec.Picture.Internal import take_bytes  #22 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Scan import Component  #23 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Scan import read_scan  #23 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Scan import Scan  #23 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import at_quality  #24 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import CHROMA  #24 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import CHROMA_CODES  #24 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import CodeSpec  #24 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import Lookup  #24 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import lookup_table  #24 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import LUMA  #24 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import LUMA_CODES  #24 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import written_codes  #24 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import ZIGZAG  #24 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Transform import forward  #36 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Transform import inverse  #36 (line in Coconut source)
from prelude.Codec.Picture.Metadata import basicMetadata  #37 (line in Coconut source)
from prelude.Codec.Picture.Metadata import dotsPerCentiMeterToDotPerInch  #37 (line in Coconut source)
from prelude.Codec.Picture.Metadata import DpiX  #37 (line in Coconut source)
from prelude.Codec.Picture.Metadata import DpiY  #37 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #37 (line in Coconut source)
from prelude.Codec.Picture.Metadata import SourceJpeg  #37 (line in Coconut source)
from prelude.Codec.Picture.Types import convertImage  #45 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #45 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #45 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelCMYK8  #45 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #45 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA8  #45 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYCbCr8  #45 (line in Coconut source)

# Reading:


class _Frame(_coconut.typing.NamedTuple("_Frame", [("width", 'int'), ("height", 'int'), ("across", 'int'), ("down", 'int'), ("components", '_coconut.typing.Sequence[Component]')])):  #58 (line in Coconut source)
    """across and down are the most that any component has."""  #59 (line in Coconut source)


    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('width', 'height', 'across', 'down', 'components')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        width: int  #58 (line in Coconut source)
        height: int  #58 (line in Coconut source)
        across: int  #58 (line in Coconut source)
        down: int  #58 (line in Coconut source)
        components: _coconut.typing.Sequence[Component]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, height, across, down, components,) = _coconut.data_field_getters(5)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'height', 'across', 'down', 'components'))  #58 (line in Coconut source)

class _State(_coconut.typing.NamedTuple("_State", [("metas", 'Metadatas'), ("tables", 'T.Mapping[int, T.List[int]]'), ("codes", 'T.Mapping[(_coconut.typing.Tuple[int, int]), Lookup]'), ("restart", 'int'), ("frame", '_coconut.typing.Optional[_Frame]'), ("adobe", '_coconut.typing.Optional[int]')])):  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    __slots__ = ()  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    _coconut_is_data = True  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    __match_args__ = ('metas', 'tables', 'codes', 'restart', 'frame', 'adobe')  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    def __eq__(self, other):  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    def __hash__(self):  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    if not TYPE_CHECKING:  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        metas: Metadatas  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        tables: T.Mapping[int, T.List[int]]  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        codes: T.Mapping[(_coconut.typing.Tuple[int, int]), Lookup]  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        restart: int  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        frame: _coconut.typing.Optional[_Frame]  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        adobe: _coconut.typing.Optional[int]  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (metas, tables, codes, restart, frame, adobe,) = _coconut.data_field_getters(6)  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    def __new__(cls,  #62 (line in Coconut source)
        metas: Metadatas=Metadatas(),  #63 (line in Coconut source)
        tables: T.Mapping[int, T.List[int]]={},  #64 (line in Coconut source)
        codes: T.Mapping[(_coconut.typing.Tuple[int, int]), Lookup]={},  #65 (line in Coconut source)
        restart: int=0,  #66 (line in Coconut source)
        frame: _coconut.typing.Optional[_Frame]=None,  #67 (line in Coconut source)
        adobe: _coconut.typing.Optional[int]=None):  # how an Adobe program says the colors are changed  #68 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (metas, tables, codes, restart, frame, adobe))  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    if not TYPE_CHECKING:  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
        _field_defaults = {"metas": __new__.__defaults__[0], "tables": __new__.__defaults__[1], "codes": __new__.__defaults__[2], "restart": __new__.__defaults__[3], "frame": __new__.__defaults__[4], "adobe": __new__.__defaults__[5]}  # how an Adobe program says the colors are changed  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('metas', 'tables', 'codes', 'restart', 'frame', 'adobe'))  # how an Adobe program says the colors are changed  #62 (line in Coconut source)


# (a mark's number, what's in it, and what comes after it until the next one)
if TYPE_CHECKING:  #73 (line in Coconut source)
    _Mark = _coconut.TypeAliasType("_Mark", '(_coconut.typing.Tuple[int, bytes, bytes])')  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _Mark = _coconut_type_alias('_Mark', '(_coconut.typing.Tuple[int, bytes, bytes])', _coconut.globals())  #73 (line in Coconut source)



@_coconut_tco  #76 (line in Coconut source)
def _marks(contents: bytes) -> _coconut.typing.Iterable[_Mark]:  #76 (line in Coconut source)
    if contents[:2] != b"\xff\xd8":  #77 (line in Coconut source)
        raise ImageError("Invalid marker used")  #78 (line in Coconut source)

    def next_mark(at: int):  #80 (line in Coconut source)
        start = contents.find(b"\xff", at)  #81 (line in Coconut source)
        if start < 0 or start + 1 >= len(contents) or contents[start + 1] == 0xD9:  #82 (line in Coconut source)
            return None  #83 (line in Coconut source)
        mark = contents[start + 1]  #84 (line in Coconut source)
        if mark in (0, 1, 0xFF) or 0xD0 <= mark <= 0xD8:  #85 (line in Coconut source)
# these have nothing in them
            return ((mark, b"", b""), start + 1 + (mark != 0xFF))  #87 (line in Coconut source)
        size = unpack_from(">H", contents, start + 2)[0]  #88 (line in Coconut source)
        inside = take_bytes(contents, start + 4, size - 2)  #89 (line in Coconut source)
        after = start + 2 + size  #90 (line in Coconut source)
        if mark != 0xDA:  #91 (line in Coconut source)
            return ((mark, inside, b""), after)  #92 (line in Coconut source)
        end = _AFTER_SCAN.search(contents, after)  #93 (line in Coconut source)
        until = end.start() if end else len(contents)  #94 (line in Coconut source)
        return ((mark, inside, contents[after:until]), until)  #95 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_mark, None, lambda: {"int": lambda: int})  #80 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(next_mark, 2)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marks)  #76 (line in Coconut source)


_AFTER_SCAN = re.compile(br"\xff+[^\x00\xd0-\xd7\xff]")  #100 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    def _step(state: _State, mark: _Mark) -> _State:  #103 (line in Coconut source)
        """What's known after a mark."""  #103 (line in Coconut source)

        _coconut_case_item_0 = mark  #106 (line in Coconut source)
        if _coconut.bool():  #106 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #106 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #106 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            _coconut_case_inside_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            return _coconut_update(state, (("tables",),  #106 (line in Coconut source)
                "=", {**state.tables, **_quantization_tables(_coconut_case_inside_0)}), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.tables)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #107 (line in Coconut source)
        _coconut_case_item_2 = mark  #109 (line in Coconut source)
        if _coconut.bool():  #109 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #109 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 3  #109 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            _coconut_case_inside_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            return _coconut_update(state, (("codes",),  #109 (line in Coconut source)
                "=", {**state.codes, **_code_tables(_coconut_case_inside_1)}), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.codes)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #110 (line in Coconut source)
        _coconut_case_item_4 = mark  #112 (line in Coconut source)
        if _coconut.bool():  #112 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #112 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 3  #112 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #112 (line in Coconut source)
            _coconut_case_inside_2 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #112 (line in Coconut source)
            return _coconut_update(state, (("restart",), "=", unpack_from(">H", _coconut_case_inside_2)[0]), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.restart)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #112 (line in Coconut source)
        _coconut_case_item_6 = mark  #113 (line in Coconut source)
        if _coconut.bool():  #113 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #113 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 3  #113 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #113 (line in Coconut source)
            _coconut_case_inside_3 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #113 (line in Coconut source)
            return _coconut_update(state, (("frame",), "=", _frame(_coconut_case_inside_3)), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.frame)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #113 (line in Coconut source)
        _coconut_case_item_8 = mark  #114 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #114 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 3  #114 (line in Coconut source)
            kind = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #114 (line in Coconut source)
            if 0xC3 <= kind <= 0xCF:  #114 (line in Coconut source)
                raise ImageError("Unknown JPG kind")  #115 (line in Coconut source)
        _coconut_case_item_9 = mark  #116 (line in Coconut source)
        if _coconut.bool():  #116 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #116 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 3  #116 (line in Coconut source)
            _coconut_case_item_10 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            _coconut_case_inside_4 = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            contents = _coconut_case_item_9[2]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            _scan(state, _coconut_case_inside_4, contents)  #117 (line in Coconut source)
            return state  #118 (line in Coconut source)
        _coconut_case_item_11 = mark  #119 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #119 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 3  #119 (line in Coconut source)
            _coconut_case_item_12 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
            _coconut_case_inside_5 = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
            if _coconut_case_inside_5[:5] == b"JFIF\0" and len(_coconut_case_inside_5) >= 12:  #119 (line in Coconut source)
                return _coconut_update(state, (("metas",),  #120 (line in Coconut source)
                    "=", mappend(state.metas, _resolution(*unpack_from(">BHH", _coconut_case_inside_5, 7)))), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.metas)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #121 (line in Coconut source)
        _coconut_case_item_13 = mark  #123 (line in Coconut source)
        if _coconut.bool():  #123 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #123 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 3  #123 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
            _coconut_case_inside_6 = _coconut_case_item_13[1]  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
            if _coconut_case_inside_6[:6] == b"Exif\0\0":  #123 (line in Coconut source)
                return _coconut_update(state, (("metas",), "=", mappend(state.metas, _exif(_coconut_case_inside_6[6:]))), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.metas)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #124 (line in Coconut source)
        _coconut_case_item_15 = mark  #125 (line in Coconut source)
        if _coconut.bool():  #125 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_15, (_coconut.str, _coconut.bytes))  #125 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 3  #125 (line in Coconut source)
            _coconut_case_item_16 = _coconut_case_item_15[0]  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)
            _coconut_case_inside_7 = _coconut_case_item_15[1]  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)
            if _coconut_case_inside_7[:5] == b"Adobe" and len(_coconut_case_inside_7) >= 12:  #127 (line in Coconut source)
                return _coconut_update(state, (("adobe",), "=", _coconut_case_inside_7[11]), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.adobe)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #128 (line in Coconut source)
        return state  #129 (line in Coconut source)


else:  #103 (line in Coconut source)
    @_coconut_match_params('2 state, mark', {"state": '_State', "mark": '_Mark', "return": '_State'})  #103 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """What's known after a mark."""  #103 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #106 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 3) and (_coconut_match_temp_0[0] == 0xDB):  #106 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_0[1]  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                state = _coconut_match_set_name_state  #106 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #106 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #106 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)

                return _coconut_update(state, (("tables",),  #106 (line in Coconut source)
                    "=", {**state.tables, **_quantization_tables(inside)}), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.tables)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if not TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #109 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #109 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[0]  #109 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #109 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3) and (_coconut_match_temp_1[0] == 0xC4):  #109 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_1[1]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    state = _coconut_match_set_name_state  #109 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #109 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #109 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)

                    return _coconut_update(state, (("codes",),  #109 (line in Coconut source)
                        "=", {**state.codes, **_code_tables(inside)}), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.codes)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #112 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[0]  #112 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #112 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 3) and (_coconut_match_temp_2[0] == 0xDD):  #112 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_2[1]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
                if _coconut_match_check_0:  #112 (line in Coconut source)
                    state = _coconut_match_set_name_state  #112 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #112 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #112 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)

                    return _coconut_update(state, (("restart",), "=", unpack_from(">H", inside)[0]), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.restart)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #113 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[0]  #113 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #113 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 3):  #113 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_3[1]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    _coconut_match_check_0 = False  #113 (line in Coconut source)
                    if not _coconut_match_check_0:  #113 (line in Coconut source)
                        if _coconut_match_temp_4 == 0xC0:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)

                    if not _coconut_match_check_0:  #113 (line in Coconut source)
                        if _coconut_match_temp_4 == 0xC1:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)

                    if not _coconut_match_check_0:  #113 (line in Coconut source)
                        if _coconut_match_temp_4 == 0xC2:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)

                if _coconut_match_check_0:  #113 (line in Coconut source)
                    state = _coconut_match_set_name_state  #113 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #113 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #113 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)

                    return _coconut_update(state, (("frame",), "=", _frame(inside)), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.frame)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #114 (line in Coconut source)
                if _coconut_match_args_len == 2:  #114 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #114 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 3):  #114 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_5[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #114 (line in Coconut source)
                    if 0xC3 <= kind <= 0xCF:  #114 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #114 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)

                        raise ImageError("Unknown JPG kind")  #115 (line in Coconut source)
                    else:  #114 (line in Coconut source)
                        _coconut_match_check_0 = False  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #116 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3) and (_coconut_match_temp_6[0] == 0xDA):  #116 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_6[1]  #116 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut_match_temp_6[2]  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                state = _coconut_match_set_name_state  #116 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #116 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #116 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #116 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                _scan(state, inside, contents)  #117 (line in Coconut source)
                return state  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #119 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 3) and (_coconut_match_temp_7[0] == 0xE0):  #119 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_7[1]  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                state = _coconut_match_set_name_state  #119 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #119 (line in Coconut source)
                if inside[:5] == b"JFIF\0" and len(inside) >= 12:  #119 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #119 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)

                    return _coconut_update(state, (("metas",),  #120 (line in Coconut source)
                        "=", mappend(state.metas, _resolution(*unpack_from(">BHH", inside, 7)))), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.metas)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #121 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_0 = False  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #123 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 3) and (_coconut_match_temp_8[0] == 0xE1):  #123 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_8[1]  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                state = _coconut_match_set_name_state  #123 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #123 (line in Coconut source)
                if inside[:6] == b"Exif\0\0":  #123 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #123 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)

                    return _coconut_update(state, (("metas",), "=", mappend(state.metas, _exif(inside[6:]))), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.metas)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #124 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_0 = False  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #125 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 3) and (_coconut_match_temp_9[0] == 0xEE):  #125 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_9[1]  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                state = _coconut_match_set_name_state  #125 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #125 (line in Coconut source)
                if inside[:5] == b"Adobe" and len(inside) >= 12:  #127 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #125 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)

                    return _coconut_update(state, (("adobe",), "=", inside[11]), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.adobe)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None))  #128 (line in Coconut source)
                else:  #127 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                state = _coconut_match_set_name_state  #129 (line in Coconut source)

                return state  #129 (line in Coconut source)



        if _coconut_match_check_0 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




@_coconut_tco  #132 (line in Coconut source)
def _resolution(unit: int, across: int, down: int) -> Metadatas:  #132 (line in Coconut source)
    _coconut_case_match_to_0 = unit  #133 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #134 (line in Coconut source)
    if TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #134 (line in Coconut source)
    if _coconut_case_match_to_0 == 1:  #134 (line in Coconut source)
        _coconut_case_match_check_0 = True  #134 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)({DpiX(): across, DpiY(): down})  #134 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #135 (line in Coconut source)
        if _coconut_case_match_to_0 == 2:  #135 (line in Coconut source)
            _coconut_case_match_check_0 = True  #135 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
            return _coconut_tail_call_of(Metadatas)({  #135 (line in Coconut source)
                DpiX(): dotsPerCentiMeterToDotPerInch(across), DpiY(): dotsPerCentiMeterToDotPerInch(down)})  #136 (line in Coconut source)
    return _coconut_tail_call_of(Metadatas)()  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolution)  #132 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _exif(contents: bytes) -> Metadatas:  #141 (line in Coconut source)
    """What a camera says, if that can be read."""  #142 (line in Coconut source)
    try:  #143 (line in Coconut source)
        order, at = read_header(contents)  #144 (line in Coconut source)
        return metadata_of(read_directory(order, contents, at))  #145 (line in Coconut source)
    except (ValueError, ArithmeticError, _StructError):  #146 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)()  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exif)  #141 (line in Coconut source)


def _quantization_tables(inside: bytes) -> T.Mapping[int, T.List[int]]:  #150 (line in Coconut source)
    """What the coefficients were divided by, in the order that blocks have them in."""  #151 (line in Coconut source)

    def next_table(at: int):  #153 (line in Coconut source)
        if at >= len(inside):  #154 (line in Coconut source)
            return None  #155 (line in Coconut source)
        kind = inside[at]  #156 (line in Coconut source)
        long = kind >> 4 > 0  #157 (line in Coconut source)
        table = unpack_from(">64H" if long else ">64B", inside, at + 1)  #158 (line in Coconut source)
        in_order = [n for _, n in sorted(zip(ZIGZAG[:64], table))]  #159 (line in Coconut source)
        return ((kind & 15, in_order), at + 1 + (128 if long else 64))  #160 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_table, None, lambda: {"int": lambda: int})  #153 (line in Coconut source)


    return dict(unfold(next_table, 0))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quantization_tables)  #150 (line in Coconut source)


def _code_tables(inside: bytes) -> T.Mapping[(_coconut.typing.Tuple[int, int]), Lookup]:  #165 (line in Coconut source)
    """Codes, by whether they're for first coefficients (0) or for the others (1), and by number."""  #166 (line in Coconut source)

    def next_table(at: int):  #168 (line in Coconut source)
        if at >= len(inside):  #169 (line in Coconut source)
            return None  #170 (line in Coconut source)
        kind, sizes = inside[at], take_bytes(inside, at + 1, 16)  #171 (line in Coconut source)
        symbols = take_bytes(inside, at + 17, sum(sizes))  #172 (line in Coconut source)
        return (  #173 (line in Coconut source)
            ((kind >> 4, kind & 15), lookup_table(sizes, symbols)),  #174 (line in Coconut source)
            at + 17 + len(symbols))  #175 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_table, None, lambda: {"int": lambda: int})  #168 (line in Coconut source)


    return dict(unfold(next_table, 0))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_code_tables)  #165 (line in Coconut source)


def _frame(inside: bytes) -> _Frame:  #181 (line in Coconut source)
    precision, height, width, how_many = unpack_from(">BHHB", inside)  #182 (line in Coconut source)
    if precision != 8 or not width or not height:  #183 (line in Coconut source)
        raise ImageError("Unknown JPG kind")  #184 (line in Coconut source)
    given = [(name, both >> 4, both & 15, table) for name, both, table in (  #185 (line in Coconut source)
        take_bytes(inside, 6 + 3 * i, 3) for i in range(how_many))]  #186 (line in Coconut source)
    if (  #188 (line in Coconut source)
        not all((0 < across <= 4 and 0 < down <= 4 for _, across, down, _ in given))  #189 (line in Coconut source)
        or not given):  #190 (line in Coconut source)
        raise ImageError("Invalid sampling factor")  #192 (line in Coconut source)
    most_across, most_down = (  #193 (line in Coconut source)
        max((across for _, across, _, _ in given)), max((down for _, _, down, _ in given)))  #194 (line in Coconut source)
    columns, rows = _up(width, 8 * most_across), _up(height, 8 * most_down)  #196 (line in Coconut source)
    components = [  #197 (line in Coconut source)
        Component(  #198 (line in Coconut source)
            name,  #199 (line in Coconut source)
            across,  #200 (line in Coconut source)
            down,  #201 (line in Coconut source)
            table,  #202 (line in Coconut source)
            _up(width * across, 8 * most_across),  #203 (line in Coconut source)
            _up(height * down, 8 * most_down),  #204 (line in Coconut source)
            columns * across,  #205 (line in Coconut source)
            [[0,] * 64 for _ in range(columns * across * rows * down)])  #206 (line in Coconut source)
        for name, across, down, table in given]  #208 (line in Coconut source)
    return _Frame(width, height, most_across, most_down, components)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frame)  #181 (line in Coconut source)


def _up(n: int, by: int) -> int:  #213 (line in Coconut source)
    return -(-n // by)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up)  #213 (line in Coconut source)


def _scan(state: _State, inside: bytes, contents: bytes) -> None:  #216 (line in Coconut source)
    """Read a scan into the blocks of the frame."""  #217 (line in Coconut source)
    frame = state.frame  #218 (line in Coconut source)
    if frame is None:  #219 (line in Coconut source)
        raise ImageError("Invalid JPG file, a scan is before the frame")  #220 (line in Coconut source)
    how_many = inside[0]  #221 (line in Coconut source)
    given = [(inside[1 + 2 * i], inside[2 + 2 * i]) for i in range(how_many)]  #222 (line in Coconut source)
    first, last, both = take_bytes(inside, 1 + 2 * how_many, 3)  #223 (line in Coconut source)
    by_ident = {part.name: part for part in frame.components}  #224 (line in Coconut source)
    parts = [(  #225 (line in Coconut source)
            by_ident[name],  #227 (line in Coconut source)
            state.codes.get((0, codes >> 4), _NO_CODES),  #228 (line in Coconut source)
            state.codes.get((1, codes & 15), _NO_CODES))  #229 (line in Coconut source)
        for name, codes in given  #231 (line in Coconut source)
        if name in by_ident]  #232 (line in Coconut source)
    if not parts or last > 63 or first > last:  #234 (line in Coconut source)
        raise ImageError("Invalid scan")  #235 (line in Coconut source)
    groups = (_up(frame.width, 8 * frame.across), _up(frame.height, 8 * frame.down))  #236 (line in Coconut source)
    read_scan(  #237 (line in Coconut source)
        Scan(parts, first, last, both >> 4, both & 15), contents, groups, state.restart)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scan)  #216 (line in Coconut source)


_NO_CODES: Lookup = [(16, 0, 0),] * 65536  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)


def _plane(frame: _Frame, part: Component, scale: T.List[int]) -> bytes:  #245 (line in Coconut source)
    """A component's samples, for each pixel of the image."""  #246 (line in Coconut source)

    def lines_of(row: int) -> T.List[bytes]:  #248 (line in Coconut source)
        """The eight lines in a row of blocks."""  #249 (line in Coconut source)
        blocks = part.blocks[row * part.columns:][:part.width]  #250 (line in Coconut source)
        tiles = [inverse(block, scale) for block in blocks]  #251 (line in Coconut source)
        return [_widened(b"".join(line), frame, part) for line in zip(*tiles)]  #252 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines_of, None, lambda: {"int": lambda: int, "T": lambda: T, "bytes": lambda: bytes})  #248 (line in Coconut source)


    lines = list(flatten((lines_of(row) for row in range(part.height))))  #254 (line in Coconut source)
    return b"".join((lines[y * part.down // frame.down] for y in range(frame.height)))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plane)  #245 (line in Coconut source)


def _widened(line: bytes, frame: _Frame, part: Component) -> bytes:  #258 (line in Coconut source)
    if part.across == frame.across:  #259 (line in Coconut source)
        return line[:frame.width]  #260 (line in Coconut source)
    if frame.across % part.across == 0:  #261 (line in Coconut source)
        return interleaved([line,] * (frame.across // part.across))[:frame.width]  #262 (line in Coconut source)
    return bytes((line[x * part.across // frame.across] for x in range(frame.width)))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_widened)  #258 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _colored(names: T.Tuple[int, ...], adobe: _coconut.typing.Optional[int], width: int, height: int, planes: T.List[bytes]) -> Image[T.Any]:  #266 (line in Coconut source)
        """An image from its planes, by the names of its components and what Adobe's programs say."""  #266 (line in Coconut source)

        if _coconut.isinstance(names, _coconut.abc.Sequence) and _coconut.len(names) == 1:  #275 (line in Coconut source)
            return Image(width, height, planes[0], Pixel8)  #275 (line in Coconut source)
        if _coconut.isinstance(names, _coconut.abc.Sequence) and _coconut.len(names) == 2:  #276 (line in Coconut source)
            return Image(  #276 (line in Coconut source)
                width, height, interleaved(planes), PixelYA8)  #277 (line in Coconut source)
        _coconut_case_names_0 = _coconut_sentinel  #279 (line in Coconut source)
        if len(_coconut_case_names_0) == 3:  #279 (line in Coconut source)
            return Image(  #280 (line in Coconut source)
                width,  #281 (line in Coconut source)
                height,  #282 (line in Coconut source)
                interleaved(planes),  #283 (line in Coconut source)
                PixelRGB8 if adobe == 0 or bytes(_coconut_case_names_0) == b"RGB" else PixelYCbCr8)  #284 (line in Coconut source)
        _coconut_case_item_17 = planes  #286 (line in Coconut source)
        if adobe == 2 and _coconut.bool():  #286 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #286 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) >= 1  #286 (line in Coconut source)
            key = _coconut_case_item_17[-1]  # pyright: ignore[reportGeneralTypeIssues]  #286 (line in Coconut source)
            colors = _coconut.list(_coconut_case_item_17)[0:-1]  #286 (line in Coconut source)
# (these are the opposite of what they should be)
            rgb = convertImage(  #288 (line in Coconut source)
                PixelRGB8, Image(width, height, interleaved(colors), PixelYCbCr8)  #289 (line in Coconut source)
                ).imageData  #290 (line in Coconut source)
            _coconut_case_planes_0 = [rgb[0::3], rgb[1::3], rgb[2::3], key.translate(_OPPOSITE)]  #291 (line in Coconut source)
            return Image(width, height, interleaved(_coconut_case_planes_0), PixelCMYK8)  #292 (line in Coconut source)
        _coconut_case_names_1 = _coconut_sentinel  #293 (line in Coconut source)
        if len(_coconut_case_names_1) == 4:  #293 (line in Coconut source)
            return Image(  #293 (line in Coconut source)
                width,  #294 (line in Coconut source)
                height,  #295 (line in Coconut source)
                interleaved(  #296 (line in Coconut source)
                    planes if adobe is None else [plane.translate(_OPPOSITE) for plane in planes]),  #297 (line in Coconut source)
                PixelCMYK8)  #299 (line in Coconut source)
        raise ImageError("Unknown color space")  #302 (line in Coconut source)


else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('0 names, adobe, width, height, planes', {"names": 'T.Tuple[int, ...]', "adobe": '_coconut.typing.Optional[int]', "width": 'int', "height": 'int', "planes": 'T.List[bytes]', "return": 'Image[T.Any]'})  #266 (line in Coconut source)
    def _colored(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """An image from its planes, by the names of its components and what Adobe's programs say."""  #266 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #266 (line in Coconut source)
        if not _coconut_match_check_1:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("planes" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #275 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("height")  #275 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("planes")  #275 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 1):  #275 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_11  #275 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_12  #275 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_match_temp_13  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_match_check_1:  #275 (line in Coconut source)
                width = _coconut_match_set_name_width  #275 (line in Coconut source)
                height = _coconut_match_set_name_height  #275 (line in Coconut source)
                planes = _coconut_match_set_name_planes  #275 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #275 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _colored\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)

                return _coconut_tail_call_of(Image)(width, height, planes[0], Pixel8)  #275 (line in Coconut source)

        if not _coconut_match_check_1:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("planes" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #276 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("height")  #276 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("planes")  #276 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #276 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_15  #276 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_16  #276 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_match_temp_17  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_1 = True  #276 (line in Coconut source)
            if _coconut_match_check_1:  #276 (line in Coconut source)
                width = _coconut_match_set_name_width  #276 (line in Coconut source)
                height = _coconut_match_set_name_height  #276 (line in Coconut source)
                planes = _coconut_match_set_name_planes  #276 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #276 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _colored\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #276 (line in Coconut source)

                return _coconut_tail_call_of(Image)(  #276 (line in Coconut source)
                    width, height, interleaved(planes), PixelYA8)  #277 (line in Coconut source)

        if not _coconut_match_check_1:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("adobe" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("planes" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("names")  #279 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("adobe")  #279 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #279 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("height")  #279 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("planes")  #279 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_18  #279 (line in Coconut source)
                _coconut_match_set_name_adobe = _coconut_match_temp_19  #279 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_20  #279 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_match_temp_21  #279 (line in Coconut source)
                _coconut_match_set_name_planes = _coconut_match_temp_22  #279 (line in Coconut source)
                if not _coconut_match_kwargs:  #279 (line in Coconut source)
                    _coconut_match_check_1 = True  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                names = _coconut_match_set_name_names  #279 (line in Coconut source)
                adobe = _coconut_match_set_name_adobe  #279 (line in Coconut source)
                width = _coconut_match_set_name_width  #279 (line in Coconut source)
                height = _coconut_match_set_name_height  #279 (line in Coconut source)
                planes = _coconut_match_set_name_planes  #279 (line in Coconut source)
                if len(names) == 3:  #279 (line in Coconut source)

                    return _coconut_tail_call_of(Image)(  #280 (line in Coconut source)
                        width,  #281 (line in Coconut source)
                        height,  #282 (line in Coconut source)
                        interleaved(planes),  #283 (line in Coconut source)
                        PixelRGB8 if adobe == 0 or bytes(names) == b"RGB" else PixelYCbCr8)  #284 (line in Coconut source)
                else:  #279 (line in Coconut source)
                    _coconut_match_check_1 = False  #279 (line in Coconut source)

        if not _coconut_match_check_1:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs) and ("height" not in _coconut_match_kwargs):  #286 (line in Coconut source)
                if (_coconut_match_args[1] == 2) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[4], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[4], _coconut.list)) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Iterable))):  #286 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #286 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_args[3]  #286 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut.list(_coconut_match_args[4])  #286 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_23) >= 1:  #286 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_23[-1]  #286 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23[:-1]  #286 (line in Coconut source)
                        _coconut_match_set_name_colors = _coconut_match_temp_24  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_1 = True  #286 (line in Coconut source)
            if _coconut_match_check_1:  #286 (line in Coconut source)
                width = _coconut_match_set_name_width  #286 (line in Coconut source)
                height = _coconut_match_set_name_height  #286 (line in Coconut source)
                key = _coconut_match_set_name_key  #286 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #286 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[4], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[4], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[4], _coconut.str_like_types))):  #286 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _colored\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #286 (line in Coconut source)

                rgb = convertImage(  #288 (line in Coconut source)
                    PixelRGB8, Image(width, height, interleaved(colors), PixelYCbCr8)  #289 (line in Coconut source)
                    ).imageData  #290 (line in Coconut source)
                planes = [rgb[0::3], rgb[1::3], rgb[2::3], key.translate(_OPPOSITE)]  #291 (line in Coconut source)
                return _coconut_tail_call_of(Image)(width, height, interleaved(planes), PixelCMYK8)  #292 (line in Coconut source)

        if not _coconut_match_check_1:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #293 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("adobe" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("planes" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("names")  #293 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("adobe")  #293 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #293 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("height")  #293 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("planes")  #293 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_25  #293 (line in Coconut source)
                _coconut_match_set_name_adobe = _coconut_match_temp_26  #293 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_27  #293 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_match_temp_28  #293 (line in Coconut source)
                _coconut_match_set_name_planes = _coconut_match_temp_29  #293 (line in Coconut source)
                if not _coconut_match_kwargs:  #293 (line in Coconut source)
                    _coconut_match_check_1 = True  #293 (line in Coconut source)
            if _coconut_match_check_1:  #293 (line in Coconut source)
                names = _coconut_match_set_name_names  #293 (line in Coconut source)
                adobe = _coconut_match_set_name_adobe  #293 (line in Coconut source)
                width = _coconut_match_set_name_width  #293 (line in Coconut source)
                height = _coconut_match_set_name_height  #293 (line in Coconut source)
                planes = _coconut_match_set_name_planes  #293 (line in Coconut source)
                if len(names) == 4:  #293 (line in Coconut source)

                    return _coconut_tail_call_of(Image)(  #293 (line in Coconut source)
                        width,  #294 (line in Coconut source)
                        height,  #295 (line in Coconut source)
                        interleaved(  #296 (line in Coconut source)
                            planes if adobe is None else [plane.translate(_OPPOSITE) for plane in planes]),  #297 (line in Coconut source)
                        PixelCMYK8)  #299 (line in Coconut source)
                else:  #293 (line in Coconut source)
                    _coconut_match_check_1 = False  #293 (line in Coconut source)

        if not _coconut_match_check_1:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 5:  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_1 = True  #301 (line in Coconut source)
            if _coconut_match_check_1:  #301 (line in Coconut source)

                raise ImageError("Unknown color space")  #302 (line in Coconut source)



        if _coconut_match_check_1 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _colored', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)




_OPPOSITE = bytes(range(256))[::-1]  #305 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[Image[T.Any], Metadatas]):  #308 (line in Coconut source)
    state = reduce(_step, _marks(contents), _State())  #309 (line in Coconut source)
    frame = state.frame  #310 (line in Coconut source)
    if frame is None:  #311 (line in Coconut source)
        raise ImageError("Unknown JPG kind")  #312 (line in Coconut source)
    if not state.tables:  #313 (line in Coconut source)
        raise ImageError("Invalid JPG file, no quantization table")  #314 (line in Coconut source)
    planes = [  #315 (line in Coconut source)
        _plane(  #316 (line in Coconut source)
            frame,  #317 (line in Coconut source)
            part,  #318 (line in Coconut source)
            (next(iter(state.tables.values())) if (__coconut_none_coalesce_0__ := state.tables.get(part.table)) is None else __coconut_none_coalesce_0__))  #319 (line in Coconut source)
        for part in frame.components]  #321 (line in Coconut source)
    names = tuple((part.name for part in frame.components))  #323 (line in Coconut source)
    return (  #324 (line in Coconut source)
        _colored(names, state.adobe, frame.width, frame.height, planes),  #325 (line in Coconut source)
        mappend(state.metas, basicMetadata(SourceJpeg(), frame.width, frame.height)))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #308 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def decodeJpeg(contents: bytes) -> Either[str, Image[T.Any]]:  #330 (line in Coconut source)
    """
    decodeJpeg :: ByteString -> Either String DynamicImage
    -- of PixelYCbCr8s, or Pixel8s, PixelYA8s, PixelRGB8s, or PixelCMYK8s
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(decodeJpegWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeJpeg)  #330 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def decodeJpegWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #338 (line in Coconut source)
    """
    decodeJpegWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #342 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeJpegWithMetadata)  #338 (line in Coconut source)


class _Written(_coconut.typing.NamedTuple("_Written", [("name", 'int'), ("detail", 'int'), ("table", 'T.List[int]'), ("codes", '(_coconut.typing.Tuple[CodeSpec, CodeSpec])'), ("number", 'int')])):  #348 (line in Coconut source)
    """How a component is written: in detail by detail blocks for each group, with the tables that have this number."""  #355 (line in Coconut source)


    __slots__ = ()  #348 (line in Coconut source)
    _coconut_is_data = True  #348 (line in Coconut source)
    __match_args__ = ('name', 'detail', 'table', 'codes', 'number')  #348 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #348 (line in Coconut source)
    def __eq__(self, other):  #348 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #348 (line in Coconut source)
    def __hash__(self):  #348 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #348 (line in Coconut source)
        name: int  #348 (line in Coconut source)
        detail: int  #348 (line in Coconut source)
        table: T.List[int]  #348 (line in Coconut source)
        codes: (_coconut.typing.Tuple[CodeSpec, CodeSpec])  #348 (line in Coconut source)
        number: int  #348 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #348 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #348 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #348 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #348 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #348 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, detail, table, codes, number,) = _coconut.data_field_getters(5)  #348 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #348 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'detail', 'table', 'codes', 'number'))  #348 (line in Coconut source)

def _written(tp: T.Any, quality: int) -> T.List[_Written]:  #358 (line in Coconut source)
    luma, chroma = at_quality(quality, LUMA), at_quality(quality, CHROMA)  #359 (line in Coconut source)
    if tp is Pixel8:  #360 (line in Coconut source)
        return [_Written(1, 1, luma, LUMA_CODES, 0),]  #361 (line in Coconut source)
    if tp is PixelYCbCr8:  #362 (line in Coconut source)
        return [  #363 (line in Coconut source)
            _Written(1, 2, luma, LUMA_CODES, 0),  #364 (line in Coconut source)
            _Written(2, 1, chroma, CHROMA_CODES, 1),  #365 (line in Coconut source)
            _Written(3, 1, chroma, CHROMA_CODES, 1)]  #366 (line in Coconut source)
    if tp is PixelRGB8 or tp is PixelCMYK8:  #368 (line in Coconut source)
        return [  #369 (line in Coconut source)
            _Written(name, 1, luma, LUMA_CODES, 0)  #370 (line in Coconut source)
            for name in (b"RGB" if tp is PixelRGB8 else b"CMYK")]  #371 (line in Coconut source)
    raise TypeError(  #373 (line in Coconut source)
        f"JPEG files can't have {tp.__name__}s (convertImage changes their type)")  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #358 (line in Coconut source)


def _blocks(img: Image[T.Any], i: int, shrunk: int) -> _coconut.typing.Callable[[int, int], T.List[int]]:  #378 (line in Coconut source)
    """The blocks of samples in a component, which can be half as wide and high as the image."""  #379 (line in Coconut source)
    each = len(img.imageData) // (img.imageWidth * img.imageHeight)  #380 (line in Coconut source)
    plane = img.imageData[i::each]  #381 (line in Coconut source)
    wide, high = img.imageWidth, img.imageHeight  #382 (line in Coconut source)
# (what's past the edges is the same as what's next to them)
    padded = [  #384 (line in Coconut source)
        line + line[-1:] * (-wide % (8 * shrunk) + 8)  #385 (line in Coconut source)
        for line in (plane[y * wide:(y + 1) * wide] for y in range(high))]  #386 (line in Coconut source)
    lines = padded if shrunk == 1 else [[  #388 (line in Coconut source)
            a + b + c + d >> 2  #390 (line in Coconut source)
            for a, b, c, d in zip(top[0::2], top[1::2], under[0::2], under[1::2])]  #391 (line in Coconut source)
        for top, under in zip(padded[0::2], padded[1::2] + padded[-1:])]  #393 (line in Coconut source)
    return lambda x, y: [  #395 (line in Coconut source)
        n - 128  #396 (line in Coconut source)
        for row in range(y * 8, y * 8 + 8)  #397 (line in Coconut source)
        for n in lines[min(row, len(lines) - 1)][x * 8:x * 8 + 8]]  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks)  #378 (line in Coconut source)


def _bits_of(n: int) -> str:  #402 (line in Coconut source)
    """The bits of a number. Those of negative ones are the opposite, so that they start with a 0."""  #403 (line in Coconut source)
    return (  #404 (line in Coconut source)
        ""  #405 (line in Coconut source)
        if not n  #406 (line in Coconut source)
        else f"{n:b}"  #407 (line in Coconut source)
        if n > 0  #408 (line in Coconut source)
        else f"{(1 << (-n).bit_length()) - 1 + n:0{(-n).bit_length()}b}")  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bits_of)  #402 (line in Coconut source)


def _coded(  #413 (line in Coconut source)
    coefficients: T.List[int],  #414 (line in Coconut source)
    before: int,  #415 (line in Coconut source)
    firsts: T.Mapping[int, str],  #416 (line in Coconut source)
    others: T.Mapping[int, str]  #417 (line in Coconut source)
    ) -> str:  #418 (line in Coconut source)
    """The bits of a block, whose coefficients are in the order that they're stored in."""  #419 (line in Coconut source)
    change = _bits_of(coefficients[0] - before)  #420 (line in Coconut source)
    kept = [(i, n) for i, n in enumerate(coefficients) if n and i]  #421 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0, n')  #423 (line in Coconut source)
    def coded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #423 (line in Coconut source)
        if TYPE_CHECKING:  #423 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_sentinel  #423 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #423 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #423 (line in Coconut source)
            last = _coconut_sentinel  #423 (line in Coconut source)
            i = _coconut_sentinel  #423 (line in Coconut source)
            n = _coconut_sentinel  #423 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #423 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #423 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs))):  #423 (line in Coconut source)
            raise _coconut_FunctionMatchError('def coded((last, i), n)', _coconut_match_args, _coconut_match_kwargs)  #423 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_args[0]  #423 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #423 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_30) == 2)):  #423 (line in Coconut source)
            raise _coconut_FunctionMatchError('def coded((last, i), n)', _coconut_match_args, _coconut_match_kwargs)  #423 (line in Coconut source)
        _coconut_match_set_name_last = _coconut_match_temp_30[0]  #423 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_30[1]  #423 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_31  #423 (line in Coconut source)
        if _coconut_match_kwargs:  #423 (line in Coconut source)
            raise _coconut_FunctionMatchError('def coded((last, i), n)', _coconut_match_args, _coconut_match_kwargs)  #423 (line in Coconut source)
        last = _coconut_match_set_name_last  #423 (line in Coconut source)
        i = _coconut_match_set_name_i  #423 (line in Coconut source)
        n = _coconut_match_set_name_n  #423 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #423 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def coded((last, i), n)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #423 (line in Coconut source)

        zeros, bits = i - last - 1, _bits_of(n)  #424 (line in Coconut source)
        return others[0xF0] * (zeros // 16) + others[zeros % 16 << 4 | len(bits)] + bits  #425 (line in Coconut source)

    if TYPE_CHECKING:  #423 (line in Coconut source)
        @_coconut_match_signature(coded)  # type: ignore  #423 (line in Coconut source)
        def coded(_coconut_match_arg_0: _coconut.typing.Any, /, n: _coconut.typing.Any): ...  #423 (line in Coconut source)


    places = zip([0, *(i for i, _ in kept)], (i for i, _ in kept))  #427 (line in Coconut source)
    ended = kept and kept[-1][0] == 63  #428 (line in Coconut source)
    return "".join([  #429 (line in Coconut source)
            firsts[len(change)],  #431 (line in Coconut source)
            change,  #432 (line in Coconut source)
            *map(coded, places, (n for _, n in kept)),  #433 (line in Coconut source)
            "" if ended else others[0]])  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coded)  #413 (line in Coconut source)


def _divided(n: int, by: int) -> int:  #439 (line in Coconut source)
    return ((n + by // 2) // by if n >= 0 else -((by // 2 - n) // by))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #439 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def _scan_contents(img: Image[T.Any], parts: T.List[_Written]) -> bytes:  #444 (line in Coconut source)
    detail = max((part.detail for part in parts))  #445 (line in Coconut source)
    columns, rows = _up(img.imageWidth, 8 * detail), _up(img.imageHeight, 8 * detail)  #446 (line in Coconut source)

    def coded_part(i: int, part: _Written) -> T.List[str]:  #448 (line in Coconut source)
        """The bits of a component's blocks, in groups."""  #449 (line in Coconut source)
        block_at = _blocks(img, i, detail // part.detail)  #450 (line in Coconut source)
        firsts, others = starmap(written_codes, part.codes)  #451 (line in Coconut source)
        places = (  #452 (line in Coconut source)
            (column * part.detail + x, row * part.detail + y)  #453 (line in Coconut source)
            for row in range(rows)  #454 (line in Coconut source)
            for column in range(columns)  #455 (line in Coconut source)
            for y in range(part.detail)  #456 (line in Coconut source)
            for x in range(part.detail))  #457 (line in Coconut source)

        def coefficients(x: int, y: int) -> T.List[int]:  #460 (line in Coconut source)
            found = [  #461 (line in Coconut source)
                _divided(n, by * 8) for n, by in zip(forward(block_at(x, y)), part.table)]  #462 (line in Coconut source)
            return [found[at] for at in ZIGZAG[:64]]  #464 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(coefficients, None, lambda: {"int": lambda: int, "T": lambda: T})  #460 (line in Coconut source)


        blocks = [coefficients(x, y) for x, y in places]  #466 (line in Coconut source)
        coded = [  #467 (line in Coconut source)
            _coded(block, before, firsts, others)  #468 (line in Coconut source)
            for block, before in zip(blocks, [0, *(block[0] for block in blocks)])]  #469 (line in Coconut source)
        each = part.detail**2  #471 (line in Coconut source)
        return ["".join(coded[at:at + each]) for at in range(0, len(coded), each)]  #472 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(coded_part, None, lambda: {"int": lambda: int, "_Written": lambda: _Written, "T": lambda: T, "str": lambda: str})  #448 (line in Coconut source)


    bits = "".join(flatten(zip(*starmap(coded_part, enumerate(parts)))))  #474 (line in Coconut source)
    whole = bits + "1" * (-len(bits) % 8)  #475 (line in Coconut source)
    return _coconut_tail_call_of(int("1" + whole, 2)  #476 (line in Coconut source)
        .to_bytes(len(whole) // 8 + 1, "big")[1:]  #478 (line in Coconut source)
        .replace)(b"\xff", b"\xff\0")  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scan_contents)  #444 (line in Coconut source)


def _mark(kind: int, inside: bytes) -> bytes:  #483 (line in Coconut source)
    return (pack(">BBH", 0xFF, kind, len(inside) + 2) + inside)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mark)  #483 (line in Coconut source)


def encodeDirectJpegAtQualityWithMetadata(  #488 (line in Coconut source)
    quality: int,  #489 (line in Coconut source)
    metas: Metadatas,  #490 (line in Coconut source)
    img: Image[T.Any]  #491 (line in Coconut source)
    ) -> bytes:  #492 (line in Coconut source)
    """
    encodeDirectJpegAtQualityWithMetadata :: JpgEncodable px => Word8 -> Metadatas -> Image px -> ByteString
    -- of Pixel8s, PixelYCbCr8s, PixelRGB8s, or PixelCMYK8s, at a quality up to 100
    """  #496 (line in Coconut source)
    parts = _written(img.pixelType, quality)  #497 (line in Coconut source)
    if not 0 < img.imageWidth < 65536 or not 0 < img.imageHeight < 65536:  #498 (line in Coconut source)
        raise ValueError("JPEG files can't have images of that size")  #499 (line in Coconut source)
    tables = {part.number: part for part in parts}  #500 (line in Coconut source)
# (JFIF files are only grey or PixelYCbCr8s, and the CMYK of Adobe's programs is the opposite of what it should be)
    is_jfif = img.pixelType in (Pixel8, PixelYCbCr8)  #502 (line in Coconut source)
    is_opposite = img.pixelType is PixelCMYK8  #503 (line in Coconut source)
    exif = {**entries_of(metas), **({} if is_jfif else dpi_entries(metas))}  #504 (line in Coconut source)
    frame = pack(">BHHB", 8, img.imageHeight, img.imageWidth, len(parts))  #505 (line in Coconut source)
    return b"".join([  #506 (line in Coconut source)
        b"\xff\xd8", *([  #507 (line in Coconut source)
                _mark(  #510 (line in Coconut source)
                    0xE0,  #511 (line in Coconut source)
                    b"JFIF\0\x01\x02\x01" + pack(  #512 (line in Coconut source)
                        ">HHBB", metas[DpiX()], metas[DpiY()], 0, 0)),]  #513 (line in Coconut source)
            if is_jfif and DpiX() in metas and DpiY() in metas  #517 (line in Coconut source)
            else []), *(  #518 (line in Coconut source)
            [_mark(0xE1, b"Exif\0\0II\x2a\0\x08\0\0\0" + write_directory(exif, 8)),]  #521 (line in Coconut source)
            if exif  #522 (line in Coconut source)
            else []),  #523 (line in Coconut source)
        *([] if is_jfif else [_mark(0xEE, b"Adobe\0\x64\0\0\0\0\0"),]),  #525 (line in Coconut source)
        _mark(0xDB, b"".join(  #526 (line in Coconut source)
            (bytes([number, *(part.table[at] for at in ZIGZAG[:64])])  #527 (line in Coconut source)
            for number, part in tables.items()))),  #528 (line in Coconut source)
        _mark(  #530 (line in Coconut source)
            0xC0,  #531 (line in Coconut source)
            frame + b"".join(  #532 (line in Coconut source)
                (bytes([part.name, part.detail * 17, part.number]) for part in parts))),  #533 (line in Coconut source)
        _mark(0xC4, b"".join(  #536 (line in Coconut source)
            (bytes([kind << 4 | number, *sizes]) + symbols  #537 (line in Coconut source)
            for number, part in tables.items()  #538 (line in Coconut source)
            for kind, (sizes, symbols) in enumerate(part.codes)))),  #539 (line in Coconut source)
        _mark(  #541 (line in Coconut source)
            0xDA,  #542 (line in Coconut source)
            bytes([  #543 (line in Coconut source)
                    len(parts),  #545 (line in Coconut source)
                    *flatten(((part.name, part.number * 17) for part in parts)),  #546 (line in Coconut source)
                    0,  #547 (line in Coconut source)
                    63,  #548 (line in Coconut source)
                    0])),  #549 (line in Coconut source)
        _scan_contents(  #553 (line in Coconut source)
            _coconut_update(img, (("imageData",),  #554 (line in Coconut source)
                "=", img.imageData.translate(_OPPOSITE)), _coconut_check=((lambda _coconut_upd_obj, _coconut_upd_0: (_coconut_update_target(_coconut_upd_obj.imageData)(_coconut_upd_0[2]),)) if TYPE_CHECKING else None)  #555 (line in Coconut source)
            ) if is_opposite else img,  #556 (line in Coconut source)
            parts),  #557 (line in Coconut source)
        b"\xff\xd9"])  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDirectJpegAtQualityWithMetadata)  #488 (line in Coconut source)


@_coconut_tco  #563 (line in Coconut source)
def encodeJpeg(img: Image[PixelYCbCr8]) -> bytes:  #563 (line in Coconut source)
    """
    encodeJpeg :: Image PixelYCbCr8 -> ByteString
    -- at a quality of 50
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(encodeJpegAtQuality)(50, img)  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeJpeg)  #563 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def encodeJpegAtQuality(quality: int, img: Image[PixelYCbCr8]) -> bytes:  #571 (line in Coconut source)
    """
    encodeJpegAtQuality :: Word8 -> Image PixelYCbCr8 -> ByteString
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of(encodeJpegAtQualityWithMetadata)(quality, Metadatas(), img)  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeJpegAtQuality)  #571 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def encodeJpegAtQualityWithMetadata(  #578 (line in Coconut source)
    quality: int,  #579 (line in Coconut source)
    metas: Metadatas,  #580 (line in Coconut source)
    img: Image[PixelYCbCr8]  #581 (line in Coconut source)
    ) -> bytes:  #582 (line in Coconut source)
    """
    encodeJpegAtQualityWithMetadata :: Word8 -> Metadatas -> Image PixelYCbCr8 -> ByteString
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(encodeDirectJpegAtQualityWithMetadata)(quality, metas, img)  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeJpegAtQualityWithMetadata)  #578 (line in Coconut source)


__all__ = [  #589 (line in Coconut source)
    "decodeJpeg",  #590 (line in Coconut source)
    "decodeJpegWithMetadata",  #591 (line in Coconut source)
    "encodeDirectJpegAtQualityWithMetadata",  #592 (line in Coconut source)
    "encodeJpeg",  #593 (line in Coconut source)
    "encodeJpegAtQuality",  #594 (line in Coconut source)
    "encodeJpegAtQualityWithMetadata"]  #595 (line in Coconut source)
