#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5fbe5e78

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/Write.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar.Write: the bytes of a tar archive, from its entries.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import BlockDevice  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import CharacterDevice  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Directory  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entry  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import EntryContent  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Format  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntry  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GnuFormat  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import HardLink  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import LinkTarget  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NamedPipe  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NormalFile  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import OtherEntryType  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import SymbolicLink  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import TarPath  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import UstarFormat  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import V7Format  #8 (line in Coconut source)


def _number(width: int, n: int) -> bytes:  #29 (line in Coconut source)
    """n in octal, or if there isn't room for it, in binary, as GNU's tar does."""  #30 (line in Coconut source)
    if 0 <= n < 8**(width - 1):  #31 (line in Coconut source)
        return f"{n:0{width - 1}o}\0".encode()  #32 (line in Coconut source)
    lead = b"\x80" if n >= 0 else b"\xff"  #33 (line in Coconut source)
    return lead + (n % 256**(width - 1)).to_bytes(width - 1, "big")  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #29 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _string(width: int, s: bytes) -> bytes:  #37 (line in Coconut source)
    return _coconut_tail_call_of(s[:width].ljust)(width, b"\0")  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #37 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _text(width: int, s: str) -> bytes:  #40 (line in Coconut source)
    return _coconut_tail_call_of(_string)(width, s.encode("utf-8", "surrogateescape"))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #40 (line in Coconut source)


class _Kind(_coconut.typing.NamedTuple("_Kind", [("code", 'str'), ("size", 'int'), ("link", 'bytes'), ("device", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('code', 'size', 'link', 'device')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        code: str  #43 (line in Coconut source)
        size: int  #43 (line in Coconut source)
        link: bytes  #43 (line in Coconut source)
        device: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code, size, link, device,) = _coconut.data_field_getters(4)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    def __new__(cls, code: str, size: int=0, link: bytes=b"", device: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #43 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (code, size, link, device))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #43 (line in Coconut source)
        _field_defaults = {"size": __new__.__defaults__[0], "link": __new__.__defaults__[1], "device": __new__.__defaults__[2]}  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code', 'size', 'link', 'device'))  #43 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    def _kind(content: EntryContent) -> _Kind:  #46 (line in Coconut source)
        """What an entry's content is, in its header."""  #46 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #46 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(NormalFile, 2)[0] or NormalFile) or _coconut.isinstance(content, _coconut.unhandled_data_type(CharacterDevice, 2)[0] or CharacterDevice) or _coconut.isinstance(content, _coconut.unhandled_data_type(BlockDevice, 2)[0] or BlockDevice) or _coconut.isinstance(content, _coconut.unhandled_data_type(Directory, 0)[0] or Directory) or _coconut.isinstance(content, _coconut.unhandled_data_type(NamedPipe, 0)[0] or NamedPipe) or _coconut.isinstance(content, _coconut.unhandled_data_type(OtherEntryType, 3)[0] or OtherEntryType) or _coconut.isinstance(content, _coconut.unhandled_data_type(HardLink, 1)[0] or HardLink) and _coconut.isinstance(content, _coconut.unhandled_data_type(SymbolicLink, 1)[0] or SymbolicLink):  #46 (line in Coconut source)
                pass  #46 (line in Coconut source)
            elif _coconut.isinstance(content, _coconut.unhandled_data_type(HardLink, 1)[0] or HardLink):  #46 (line in Coconut source)
                _coconut.match_unhandled(content)  #46 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(HardLink)(content)[0]  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(LinkTarget, 1)[0] or LinkTarget):  #46 (line in Coconut source)
                    pass  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #46 (line in Coconut source)
            elif _coconut.isinstance(content, _coconut.unhandled_data_type(SymbolicLink, 1)[0] or SymbolicLink):  #46 (line in Coconut source)
                _coconut.match_unhandled(content)  #46 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.fields_of(SymbolicLink)(content)[0]  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(LinkTarget, 1)[0] or LinkTarget):  #46 (line in Coconut source)
                    pass  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #46 (line in Coconut source)
            else:  #46 (line in Coconut source)
                _coconut.match_must_be_total(content)  #46 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, HardLink, 'HardLink', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LinkTarget, 'LinkTarget', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SymbolicLink, 'SymbolicLink', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LinkTarget, 'LinkTarget', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, CharacterDevice, 'CharacterDevice', 2)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, BlockDevice, 'BlockDevice', 2)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Directory, 'Directory', 0)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, NamedPipe, 'NamedPipe', 0)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        if _coconut.isinstance(content, NormalFile):  #49 (line in Coconut source)
            _coconut_case_size_0 = _coconut.fields_of(NormalFile)(content)[1]  #49 (line in Coconut source)
            return _Kind("0", _coconut_case_size_0)  #49 (line in Coconut source)
        if _coconut.isinstance(content, HardLink) and _coconut.bool():  #50 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(HardLink)(content)[0]  #50 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, LinkTarget)  #50 (line in Coconut source)
            _coconut_case_link_0 = _coconut.fields_of(LinkTarget)(_coconut_case_item_0)[0]  #50 (line in Coconut source)
            return _Kind("1", link=_coconut_case_link_0)  #50 (line in Coconut source)
        if _coconut.isinstance(content, SymbolicLink) and _coconut.bool():  #51 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(SymbolicLink)(content)[0]  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, LinkTarget)  #51 (line in Coconut source)
            _coconut_case_link_1 = _coconut.fields_of(LinkTarget)(_coconut_case_item_1)[0]  #51 (line in Coconut source)
            return _Kind("2", link=_coconut_case_link_1)  #51 (line in Coconut source)
        if _coconut.isinstance(content, CharacterDevice):  #52 (line in Coconut source)
            _coconut_case_major_0 = _coconut_sentinel  #52 (line in Coconut source)
            _coconut_case_minor_0 = _coconut.fields_of(CharacterDevice)(content)[1]  #52 (line in Coconut source)
            return _Kind("3", device=(_coconut_case_major_0, _coconut_case_minor_0))  #52 (line in Coconut source)
        if _coconut.isinstance(content, BlockDevice):  #53 (line in Coconut source)
            _coconut_case_major_1 = _coconut_sentinel  #53 (line in Coconut source)
            _coconut_case_minor_1 = _coconut.fields_of(BlockDevice)(content)[1]  #53 (line in Coconut source)
            return _Kind("4", device=(_coconut_case_major_1, _coconut_case_minor_1))  #53 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Directory, _coconut.typing.cast(Directory, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #54 (line in Coconut source)
        if _coconut.is_instance(content, _coconut_case_instance_0):  #54 (line in Coconut source)
            return _Kind("5")  #54 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(NamedPipe, _coconut.typing.cast(NamedPipe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #55 (line in Coconut source)
        if _coconut.is_instance(content, _coconut_case_instance_1):  #55 (line in Coconut source)
            return _Kind("6")  #55 (line in Coconut source)
        if _coconut.isinstance(content, OtherEntryType):  #56 (line in Coconut source)
            code = _coconut_sentinel  #56 (line in Coconut source)
            _coconut_case_size_1 = _coconut.fields_of(OtherEntryType)(content)[2]  #56 (line in Coconut source)
            return _Kind(code, _coconut_case_size_1)  #56 (line in Coconut source)


        raise _coconut.NotImplementedError  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'EntryContent', "return": '_Kind'})  #46 (line in Coconut source)
    def _kind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """What an entry's content is, in its header."""  #46 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NormalFile):  #49 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_1[1]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                size = _coconut_match_set_name_size  #49 (line in Coconut source)

                return _Kind("0", size)  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, HardLink):  #50 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, HardLink, 'HardLink', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #50 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #50 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, LinkTarget):  #50 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, LinkTarget, 'LinkTarget', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #50 (line in Coconut source)
                                _coconut_match_set_name_link = _coconut_match_temp_5[0]  #50 (line in Coconut source)
                                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                link = _coconut_match_set_name_link  #50 (line in Coconut source)

                return _Kind("1", link=link)  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SymbolicLink):  #51 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, SymbolicLink, 'SymbolicLink', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #51 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #51 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, LinkTarget):  #51 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, LinkTarget, 'LinkTarget', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #51 (line in Coconut source)
                                _coconut_match_set_name_link = _coconut_match_temp_9[0]  #51 (line in Coconut source)
                                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                link = _coconut_match_set_name_link  #51 (line in Coconut source)

                return _Kind("2", link=link)  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, CharacterDevice):  #52 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, CharacterDevice, 'CharacterDevice', 2)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_major = _coconut_match_temp_11[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_minor = _coconut_match_temp_11[1]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                major = _coconut_match_set_name_major  #52 (line in Coconut source)
                minor = _coconut_match_set_name_minor  #52 (line in Coconut source)

                return _Kind("3", device=(major, minor))  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, BlockDevice):  #53 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, BlockDevice, 'BlockDevice', 2)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_major = _coconut_match_temp_13[0]  #53 (line in Coconut source)
                        _coconut_match_set_name_minor = _coconut_match_temp_13[1]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                major = _coconut_match_set_name_major  #53 (line in Coconut source)
                minor = _coconut_match_set_name_minor  #53 (line in Coconut source)

                return _Kind("4", device=(major, minor))  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Directory):  #54 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Directory, 'Directory', 0)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)

                return _Kind("5")  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NamedPipe):  #55 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, NamedPipe, 'NamedPipe', 0)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)

                return _Kind("6")  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, OtherEntryType):  #56 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_19[0]  #56 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_19[2]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                code = _coconut_match_set_name_code  #56 (line in Coconut source)
                size = _coconut_match_set_name_size  #56 (line in Coconut source)

                return _Kind(code, size)  #56 (line in Coconut source)



        if _coconut_match_check_0 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _kind:', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




if TYPE_CHECKING:  #59 (line in Coconut source)
    def _device(fmt: Format, device: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]) -> bytes:  #59 (line in Coconut source)
        """The numbers of a device, which GNU's format leaves out of other entries."""  #59 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        if _coconut.isinstance(device, _coconut.abc.Sequence) and _coconut.len(device) == 2:  #62 (line in Coconut source)
            major = device[0]  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
            minor = device[1]  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
            return _number(8, major) + _number(8, minor)  #62 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(GnuFormat, _coconut.typing.cast(GnuFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #63 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_2):  #63 (line in Coconut source)
            return bytes(16)  #63 (line in Coconut source)
        return _number(8, 0) * 2  #64 (line in Coconut source)


else:  #59 (line in Coconut source)
    @_coconut_match_params('2 fmt, device', {"fmt": 'Format', "device": '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]', "return": 'bytes'})  #59 (line in Coconut source)
    def _device(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)
        """The numbers of a device, which GNU's format leaves out of other entries."""  #59 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if _coconut_match_args_len == 2:  #62 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #62 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #62 (line in Coconut source)
                    _coconut_match_set_name_major = _coconut_match_temp_20[0]  #62 (line in Coconut source)
                    _coconut_match_set_name_minor = _coconut_match_temp_20[1]  #62 (line in Coconut source)
                    if not _coconut_match_kwargs:  #62 (line in Coconut source)
                        _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                major = _coconut_match_set_name_major  #62 (line in Coconut source)
                minor = _coconut_match_set_name_minor  #62 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #62 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _device:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #62 (line in Coconut source)

                return _number(8, major) + _number(8, minor)  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            if _coconut_match_args_len == 2:  #63 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, GnuFormat):  #63 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)

                return bytes(16)  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            if _coconut_match_args_len == 2:  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)

                return _number(8, 0) * 2  #64 (line in Coconut source)



        if _coconut_match_check_1 is False:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _device:', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)




if TYPE_CHECKING:  #67 (line in Coconut source)
    def _magic(fmt: Format) -> bytes:  #67 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #67 (line in Coconut source)
            if _coconut.isinstance(fmt, _coconut.unhandled_data_type(V7Format, 0)[0] or V7Format) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(UstarFormat, 0)[0] or UstarFormat) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(GnuFormat, 0)[0] or GnuFormat):  #67 (line in Coconut source)
                pass  #67 (line in Coconut source)
            else:  #67 (line in Coconut source)
                _coconut.match_must_be_total(fmt)  #67 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, UstarFormat, 'UstarFormat', 0)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(V7Format, _coconut.typing.cast(V7Format, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #69 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_3):  #69 (line in Coconut source)
            return bytes(8)  #69 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(UstarFormat, _coconut.typing.cast(UstarFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #70 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_4):  #70 (line in Coconut source)
            return b"ustar\x0000"  #70 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(GnuFormat, _coconut.typing.cast(GnuFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #71 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_5):  #71 (line in Coconut source)
            return b"ustar  \0"  #71 (line in Coconut source)


        raise _coconut.NotImplementedError  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    @_coconut_match_params('1 fmt', {"fmt": 'Format', "return": 'bytes'})  #67 (line in Coconut source)
    def _magic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        if not _coconut_match_check_2:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, V7Format):  #69 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_2 = True  #69 (line in Coconut source)
            if _coconut_match_check_2:  #69 (line in Coconut source)

                return bytes(8)  #69 (line in Coconut source)

        if not _coconut_match_check_2:  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, UstarFormat):  #70 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, UstarFormat, 'UstarFormat', 0)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_2 = True  #70 (line in Coconut source)
            if _coconut_match_check_2:  #70 (line in Coconut source)

                return b"ustar\x0000"  #70 (line in Coconut source)

        if not _coconut_match_check_2:  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, GnuFormat):  #71 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_2 = True  #71 (line in Coconut source)
            if _coconut_match_check_2:  #71 (line in Coconut source)

                return b"ustar  \0"  #71 (line in Coconut source)



        if _coconut_match_check_2 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _magic:', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)




def _header(entry: GenEntry[T.Any, TarPath, LinkTarget]) -> bytes:  #74 (line in Coconut source)
    kind = _kind(entry.entryContent)  #75 (line in Coconut source)
    owner = entry.entryOwnership  #76 (line in Coconut source)
    before = (  #77 (line in Coconut source)
        _string(100, entry.entryTarPath.name)  #78 (line in Coconut source)
        + _number(8, entry.entryPermissions)  #79 (line in Coconut source)
        + _number(8, owner.ownerId)  #80 (line in Coconut source)
        + _number(8, owner.groupId)  #81 (line in Coconut source)
        + _number(12, kind.size)  #82 (line in Coconut source)
        + _number(12, entry.entryTime))  #83 (line in Coconut source)
    extended = (  #85 (line in Coconut source)
        _magic(entry.entryFormat)  #86 (line in Coconut source)
        + _text(32, owner.ownerName)  #87 (line in Coconut source)
        + _text(32, owner.groupName)  #88 (line in Coconut source)
        + _device(entry.entryFormat, kind.device)  #89 (line in Coconut source)
        + _string(155, entry.entryTarPath.prefix))  #90 (line in Coconut source)
    after = kind.code.encode("latin-1") + _string(100, kind.link) + (  #92 (line in Coconut source)
        b"" if entry.entryFormat == V7Format() else extended)  #93 (line in Coconut source)
    return before + b"%06o\0 " % (sum(before) + 8 * 0x20 + sum(after)) + after.ljust(356, b"\0")  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #74 (line in Coconut source)


def _padded(content: bytes, size: int) -> bytes:  #98 (line in Coconut source)
    return content + bytes(-size % 512)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #98 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def _body(content: EntryContent, fmt: Format) -> bytes:  #101 (line in Coconut source)
        """What's after an entry's header."""  #101 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        if _coconut.isinstance(content, NormalFile):  #104 (line in Coconut source)
            _coconut_case_content_0 = _coconut.fields_of(NormalFile)(content)[0]  #104 (line in Coconut source)
            _coconut_case_size_2 = _coconut.fields_of(NormalFile)(content)[1]  #104 (line in Coconut source)
            return _padded(_coconut_case_content_0, _coconut_case_size_2)  #104 (line in Coconut source)
        if _coconut.isinstance(content, OtherEntryType):  #105 (line in Coconut source)
            code = _coconut.fields_of(OtherEntryType)(content)[0]  #105 (line in Coconut source)
            _coconut_case_content_1 = _coconut.fields_of(OtherEntryType)(content)[1]  #105 (line in Coconut source)
            _coconut_case_size_3 = _coconut.fields_of(OtherEntryType)(content)[2]  #105 (line in Coconut source)
            if code not in "KL" or fmt == GnuFormat():  #105 (line in Coconut source)
                return _padded(_coconut_case_content_1, _coconut_case_size_3)  #106 (line in Coconut source)
        if _coconut.isinstance(content, OtherEntryType):  #107 (line in Coconut source)
            raise ValueError("writeEntry: long names and links are a GNU extension")  #108 (line in Coconut source)
        return b""  #109 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('1 content, fmt', {"content": 'EntryContent', "fmt": 'Format', "return": 'bytes'})  #102 (line in Coconut source)
    def _body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """What's after an entry's header."""  #101 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #101 (line in Coconut source)
        if not _coconut_match_check_3:  #104 (line in Coconut source)
            if _coconut_match_args_len == 2:  #104 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, NormalFile):  #104 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_30[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_30[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_3 = True  #104 (line in Coconut source)
            if _coconut_match_check_3:  #104 (line in Coconut source)
                content = _coconut_match_set_name_content  #104 (line in Coconut source)
                size = _coconut_match_set_name_size  #104 (line in Coconut source)

                return _coconut_tail_call_of(_padded)(content, size)  #104 (line in Coconut source)

        if not _coconut_match_check_3:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fmt" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fmt")  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, OtherEntryType):  #105 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_32  #105 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_33[0]  #105 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_33[1]  #105 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_33[2]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_3 = True  #105 (line in Coconut source)
            if _coconut_match_check_3:  #105 (line in Coconut source)
                code = _coconut_match_set_name_code  #105 (line in Coconut source)
                content = _coconut_match_set_name_content  #105 (line in Coconut source)
                size = _coconut_match_set_name_size  #105 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #105 (line in Coconut source)
                if code not in "KL" or fmt == GnuFormat():  #105 (line in Coconut source)

                    return _coconut_tail_call_of(_padded)(content, size)  #106 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut_match_check_3 = False  #105 (line in Coconut source)

        if not _coconut_match_check_3:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2:  #107 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, OtherEntryType):  #107 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_3 = True  #107 (line in Coconut source)
            if _coconut_match_check_3:  #107 (line in Coconut source)

                raise ValueError("writeEntry: long names and links are a GNU extension")  #108 (line in Coconut source)

        if not _coconut_match_check_3:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_3 = True  #109 (line in Coconut source)
            if _coconut_match_check_3:  #109 (line in Coconut source)

                return b""  #109 (line in Coconut source)



        if _coconut_match_check_3 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _body:', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




def writeEntry(entry: Entry) -> bytes:  #112 (line in Coconut source)
    """
    writeEntry :: Entry -> ByteString
    """  #115 (line in Coconut source)
    return _header(entry) + _body(entry.entryContent, entry.entryFormat)  #116 (line in Coconut source)


#: writeTrailer :: ByteString
#: -- the end of an archive
if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeEntry)  #112 (line in Coconut source)


writeTrailer = bytes(1024)  #121 (line in Coconut source)


def write(entries: _coconut.typing.Iterable[Entry]) -> bytes:  #124 (line in Coconut source)
    """
    write :: [Entry] -> ByteString
    """  #127 (line in Coconut source)
    return b"".join(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: map(writeEntry, entries), lambda: [writeTrailer,]))))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #124 (line in Coconut source)


def _read_file(path: str, size: int) -> bytes:  #131 (line in Coconut source)
    with open(path, "rb") as file:  #132 (line in Coconut source)
        found = file.read()  #133 (line in Coconut source)
    if len(found) != size:  #134 (line in Coconut source)
        raise OSError(f"defaultRead: File size changed, expecting {size}; got {len(found)}: {path}")  #135 (line in Coconut source)
    return found  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #131 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def _with_file(content: T.Any) -> T.Any:  #139 (line in Coconut source)
        """Content whose file has been read."""  #139 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        if _coconut.isinstance(content, NormalFile):  #142 (line in Coconut source)
            path = _coconut.fields_of(NormalFile)(content)[0]  #142 (line in Coconut source)
            size = _coconut.fields_of(NormalFile)(content)[1]  #142 (line in Coconut source)
            return NormalFile(_read_file(path, size), size)  #142 (line in Coconut source)
        return content  #143 (line in Coconut source)


else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('0 content', {"content": 'T.Any', "return": 'T.Any'})  #140 (line in Coconut source)
    def _with_file(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)
        """Content whose file has been read."""  #139 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not _coconut_match_check_4:  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, NormalFile):  #142 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_37[0]  #142 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_37[1]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_4 = True  #142 (line in Coconut source)
            if _coconut_match_check_4:  #142 (line in Coconut source)
                path = _coconut_match_set_name_path  #142 (line in Coconut source)
                size = _coconut_match_set_name_size  #142 (line in Coconut source)

                return _coconut_tail_call_of(NormalFile)(_read_file(path, size), size)  #142 (line in Coconut source)

        if not _coconut_match_check_4:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("content" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("content")  #143 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_38  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_4 = True  #143 (line in Coconut source)
            if _coconut_match_check_4:  #143 (line in Coconut source)
                content = _coconut_match_set_name_content  #143 (line in Coconut source)

                return content  #143 (line in Coconut source)



        if _coconut_match_check_4 is False:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_file:', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)




@_coconut_tco  #146 (line in Coconut source)
def _file_entry(entry: GenEntry[str, TarPath, LinkTarget]) -> bytes:  #146 (line in Coconut source)
    return _coconut_tail_call_of(writeEntry)(T.cast(T.Any, entry._replace(entryContent=_with_file(entry.entryContent))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_entry)  #146 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def writeEntry_(entry: GenEntry[str, TarPath, LinkTarget]) -> IO[bytes]:  #150 (line in Coconut source)
    """
    writeEntry' :: GenEntry OsPath TarPath LinkTarget -> IO ByteString
    -- an entry, reading its file (which is its content) now
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file_entry(entry))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeEntry_)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def write_(entries: _coconut.typing.Iterable[GenEntry[str, TarPath, LinkTarget]]) -> IO[bytes]:  #158 (line in Coconut source)
    """
    write' :: [GenEntry OsPath TarPath LinkTarget] -> IO ByteString
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: b"".join(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: map(_file_entry, entries), lambda: [writeTrailer,])))))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write_)  #158 (line in Coconut source)


__all__ = [  #165 (line in Coconut source)
    "writeEntry",  #166 (line in Coconut source)
    "writeTrailer",  #167 (line in Coconut source)
    "write",  #168 (line in Coconut source)
    "writeEntry_",  #169 (line in Coconut source)
    "write_"]  #170 (line in Coconut source)
