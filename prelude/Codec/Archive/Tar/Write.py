#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x69f1070c

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
    return _coconut_tail_call_of(_string)(  #40 (line in Coconut source)
        width, s.encode("utf-8", "surrogateescape"))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #40 (line in Coconut source)


class _Kind(_coconut.NamedTuple("_Kind", [("code", 'str'), ("size", 'int'), ("link", 'bytes'), ("device", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('code', 'size', 'link', 'device')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        code: str  #45 (line in Coconut source)
        size: int  #45 (line in Coconut source)
        link: bytes  #45 (line in Coconut source)
        device: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code, size, link, device,) = _coconut.data_field_getters(4)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    def __new__(cls, code: str, size: int=0, link: bytes=b"", device: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #45 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (code, size, link, device))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #45 (line in Coconut source)
        _field_defaults = {"size": __new__.__defaults__[0], "link": __new__.__defaults__[1], "device": __new__.__defaults__[2]}  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code', 'size', 'link', 'device'))  #45 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    def _kind(content: EntryContent) -> _Kind:  #48 (line in Coconut source)
        """What an entry's content is, in its header."""  #48 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #48 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(NormalFile, 2)[0] or NormalFile) or _coconut.isinstance(content, _coconut.unhandled_data_type(CharacterDevice, 2)[0] or CharacterDevice) or _coconut.isinstance(content, _coconut.unhandled_data_type(BlockDevice, 2)[0] or BlockDevice) or _coconut.isinstance(content, _coconut.unhandled_data_type(Directory, 0)[0] or Directory) or _coconut.isinstance(content, _coconut.unhandled_data_type(NamedPipe, 0)[0] or NamedPipe) or _coconut.isinstance(content, _coconut.unhandled_data_type(OtherEntryType, 3)[0] or OtherEntryType) or _coconut.isinstance(content, _coconut.unhandled_data_type(HardLink, 1)[0] or HardLink) and _coconut.isinstance(content, _coconut.unhandled_data_type(SymbolicLink, 1)[0] or SymbolicLink):  #48 (line in Coconut source)
                pass  #48 (line in Coconut source)
            elif _coconut.isinstance(content, _coconut.unhandled_data_type(HardLink, 1)[0] or HardLink):  #48 (line in Coconut source)
                _coconut.match_unhandled(content)  #48 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(HardLink)(content))[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(LinkTarget, 1)[0] or LinkTarget):  #48 (line in Coconut source)
                    pass  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #48 (line in Coconut source)
            elif _coconut.isinstance(content, _coconut.unhandled_data_type(SymbolicLink, 1)[0] or SymbolicLink):  #48 (line in Coconut source)
                _coconut.match_unhandled(content)  #48 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(SymbolicLink)(content))[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(LinkTarget, 1)[0] or LinkTarget):  #48 (line in Coconut source)
                    pass  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #48 (line in Coconut source)
            else:  #48 (line in Coconut source)
                _coconut.match_must_be_total(content)  #48 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, HardLink, 'HardLink', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LinkTarget, 'LinkTarget', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SymbolicLink, 'SymbolicLink', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LinkTarget, 'LinkTarget', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, CharacterDevice, 'CharacterDevice', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, BlockDevice, 'BlockDevice', 2)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Directory, 'Directory', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, NamedPipe, 'NamedPipe', 0)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        if _coconut.isinstance(content, NormalFile):  #51 (line in Coconut source)
            _coconut_case_size_0 = _coconut.data_fields_tuple(_coconut.fields_of(NormalFile)(content))[1]  #51 (line in Coconut source)
            return _Kind("0", _coconut_case_size_0)  #51 (line in Coconut source)
        if _coconut.isinstance(content, HardLink) and _coconut.bool():  #52 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(HardLink)(content))[0]  #52 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, LinkTarget)  #52 (line in Coconut source)
            _coconut_case_link_0 = _coconut.data_fields_tuple(_coconut.fields_of(LinkTarget)(_coconut_case_item_0))[0]  #52 (line in Coconut source)
            return _Kind("1", link=_coconut_case_link_0)  #52 (line in Coconut source)
        if _coconut.isinstance(content, SymbolicLink) and _coconut.bool():  #53 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(SymbolicLink)(content))[0]  #53 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, LinkTarget)  #53 (line in Coconut source)
            _coconut_case_link_1 = _coconut.data_fields_tuple(_coconut.fields_of(LinkTarget)(_coconut_case_item_1))[0]  #53 (line in Coconut source)
            return _Kind("2", link=_coconut_case_link_1)  #53 (line in Coconut source)
        if _coconut.isinstance(content, CharacterDevice):  #54 (line in Coconut source)
            _coconut_case_major_0 = _coconut_sentinel  #54 (line in Coconut source)
            _coconut_case_minor_0 = _coconut.data_fields_tuple(_coconut.fields_of(CharacterDevice)(content))[1]  #54 (line in Coconut source)
            return _Kind("3", device=(_coconut_case_major_0, _coconut_case_minor_0))  #54 (line in Coconut source)
        if _coconut.isinstance(content, BlockDevice):  #55 (line in Coconut source)
            _coconut_case_major_1 = _coconut_sentinel  #55 (line in Coconut source)
            _coconut_case_minor_1 = _coconut.data_fields_tuple(_coconut.fields_of(BlockDevice)(content))[1]  #55 (line in Coconut source)
            return _Kind("4", device=(_coconut_case_major_1, _coconut_case_minor_1))  #55 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Directory, _coconut.typing.cast(Directory, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        if _coconut.is_instance(content, _coconut_case_instance_0):  #56 (line in Coconut source)
            return _Kind("5")  #56 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(NamedPipe, _coconut.typing.cast(NamedPipe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #57 (line in Coconut source)
        if _coconut.is_instance(content, _coconut_case_instance_1):  #57 (line in Coconut source)
            return _Kind("6")  #57 (line in Coconut source)
        if _coconut.isinstance(content, OtherEntryType):  #58 (line in Coconut source)
            code = _coconut_sentinel  #58 (line in Coconut source)
            _coconut_case_size_1 = _coconut.data_fields_tuple(_coconut.fields_of(OtherEntryType)(content))[2]  #58 (line in Coconut source)
            return _Kind(code, _coconut_case_size_1)  #58 (line in Coconut source)


        raise _coconut.NotImplementedError  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'EntryContent', "return": '_Kind'})  #48 (line in Coconut source)
    def _kind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """What an entry's content is, in its header."""  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        if not TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, NormalFile if TYPE_CHECKING or _coconut_type(NormalFile) is _coconut_type else _coconut_checkable(NormalFile)):  #51 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_2[1]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #51 (line in Coconut source)
                        _coconut_match_check_0 = None  #51 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, NormalFile, 'NormalFile', 2, ())  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                size = _coconut_match_set_name_size  #51 (line in Coconut source)

                return _Kind("0", size)  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, HardLink if TYPE_CHECKING or _coconut_type(HardLink) is _coconut_type else _coconut_checkable(HardLink)):  #52 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, HardLink, 'HardLink', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #52 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #52 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, LinkTarget if TYPE_CHECKING or _coconut_type(LinkTarget) is _coconut_type else _coconut_checkable(LinkTarget)):  #52 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_5, LinkTarget, 'LinkTarget', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                            if _coconut_match_temp_0 is not None:  #52 (line in Coconut source)
                                _coconut_match_set_name_link = _coconut_match_temp_0[0]  #52 (line in Coconut source)
                                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                    _coconut_match_check_0 = True  #52 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #52 (line in Coconut source)
                                _coconut_match_check_0 = None  #52 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_5, LinkTarget, 'LinkTarget', 1, ())  #52 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #52 (line in Coconut source)
                        _coconut_match_check_0 = None  #52 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, HardLink, 'HardLink', 1, ())  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                link = _coconut_match_set_name_link  #52 (line in Coconut source)

                return _Kind("1", link=link)  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SymbolicLink if TYPE_CHECKING or _coconut_type(SymbolicLink) is _coconut_type else _coconut_checkable(SymbolicLink)):  #53 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, SymbolicLink, 'SymbolicLink', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #53 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #53 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_8 or _coconut.isinstance(_coconut_match_temp_8, LinkTarget if TYPE_CHECKING or _coconut_type(LinkTarget) is _coconut_type else _coconut_checkable(LinkTarget))):  #53 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, LinkTarget, 'LinkTarget', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #53 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #53 (line in Coconut source)
                                _coconut_match_set_name_link = _coconut_match_temp_9[0]  #53 (line in Coconut source)
                                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                    _coconut_match_check_0 = True  #53 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #53 (line in Coconut source)
                                _coconut_match_check_0 = None  #53 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_8, LinkTarget, 'LinkTarget', 1, ())  #53 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #53 (line in Coconut source)
                        _coconut_match_check_0 = None  #53 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, SymbolicLink, 'SymbolicLink', 1, ())  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                link = _coconut_match_set_name_link  #53 (line in Coconut source)

                return _Kind("2", link=link)  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, CharacterDevice if TYPE_CHECKING or _coconut_type(CharacterDevice) is _coconut_type else _coconut_checkable(CharacterDevice)):  #54 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, CharacterDevice, 'CharacterDevice', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_major = _coconut_match_temp_11[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_minor = _coconut_match_temp_11[1]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #54 (line in Coconut source)
                        _coconut_match_check_0 = None  #54 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, CharacterDevice, 'CharacterDevice', 2, ())  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                major = _coconut_match_set_name_major  #54 (line in Coconut source)
                minor = _coconut_match_set_name_minor  #54 (line in Coconut source)

                return _Kind("3", device=(major, minor))  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, BlockDevice if TYPE_CHECKING or _coconut_type(BlockDevice) is _coconut_type else _coconut_checkable(BlockDevice)):  #55 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, BlockDevice, 'BlockDevice', 2)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #55 (line in Coconut source)
                        _coconut_match_set_name_major = _coconut_match_temp_13[0]  #55 (line in Coconut source)
                        _coconut_match_set_name_minor = _coconut_match_temp_13[1]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #55 (line in Coconut source)
                        _coconut_match_check_0 = None  #55 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, BlockDevice, 'BlockDevice', 2, ())  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                major = _coconut_match_set_name_major  #55 (line in Coconut source)
                minor = _coconut_match_set_name_minor  #55 (line in Coconut source)

                return _Kind("4", device=(major, minor))  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Directory if TYPE_CHECKING or _coconut_type(Directory) is _coconut_type else _coconut_checkable(Directory)):  #56 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Directory, 'Directory', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #56 (line in Coconut source)
                        _coconut_match_check_0 = None  #56 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, Directory, 'Directory', 0, ())  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)

                return _Kind("5")  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NamedPipe if TYPE_CHECKING or _coconut_type(NamedPipe) is _coconut_type else _coconut_checkable(NamedPipe)):  #57 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, NamedPipe, 'NamedPipe', 0)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #57 (line in Coconut source)
                        _coconut_match_check_0 = None  #57 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, NamedPipe, 'NamedPipe', 0, ())  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)

                return _Kind("6")  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, OtherEntryType if TYPE_CHECKING or _coconut_type(OtherEntryType) is _coconut_type else _coconut_checkable(OtherEntryType)):  #58 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_19[0]  #58 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_19[2]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #58 (line in Coconut source)
                        _coconut_match_check_0 = None  #58 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, OtherEntryType, 'OtherEntryType', 3, ())  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                code = _coconut_match_set_name_code  #58 (line in Coconut source)
                size = _coconut_match_set_name_size  #58 (line in Coconut source)

                return _Kind(code, size)  #58 (line in Coconut source)



        if not _coconut_match_check_0:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _kind', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #48 (line in Coconut source)




if TYPE_CHECKING:  #61 (line in Coconut source)
    def _device(fmt: Format, device: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]) -> bytes:  #61 (line in Coconut source)
        """The numbers of a device, which GNU's format leaves out of other entries."""  #61 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((device,)))  #64 (line in Coconut source)
        if _coconut.isinstance(device, _coconut.abc.Sequence) and _coconut.len(device) == 2:  #64 (line in Coconut source)
            major = device[0]  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
            minor = device[1]  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
            return _number(8, major) + _number(8, minor)  #64 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(GnuFormat, _coconut.typing.cast(GnuFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #65 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_2):  #65 (line in Coconut source)
            return bytes(16)  #65 (line in Coconut source)
        return _number(8, 0) * 2  #66 (line in Coconut source)


else:  #61 (line in Coconut source)
    @_coconut_match_params('2 fmt, device', {"fmt": 'Format', "device": '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]', "return": 'bytes'})  #61 (line in Coconut source)
    def _device(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
        """The numbers of a device, which GNU's format leaves out of other entries."""  #61 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        if not _coconut_match_check_1:  #64 (line in Coconut source)
            if _coconut_match_args_len == 2:  #64 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #64 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2):  #64 (line in Coconut source)
                    _coconut_match_set_name_major = _coconut_match_temp_20[0]  #64 (line in Coconut source)
                    _coconut_match_set_name_minor = _coconut_match_temp_20[1]  #64 (line in Coconut source)
                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                        _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                major = _coconut_match_set_name_major  #64 (line in Coconut source)
                minor = _coconut_match_set_name_minor  #64 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #64 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (major, minor))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)

                return _number(8, major) + _number(8, minor)  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if _coconut_match_args_len == 2:  #65 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, GnuFormat if TYPE_CHECKING or _coconut_type(GnuFormat) is _coconut_type else _coconut_checkable(GnuFormat)):  #65 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #65 (line in Coconut source)
                        _coconut_match_check_1 = None  #65 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, GnuFormat, 'GnuFormat', 0, ())  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)

                return bytes(16)  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            if _coconut_match_args_len == 2:  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)

                return _number(8, 0) * 2  #66 (line in Coconut source)



        if not _coconut_match_check_1:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _device', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #61 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    def _magic(fmt: Format) -> bytes:  #69 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #69 (line in Coconut source)
            if _coconut.isinstance(fmt, _coconut.unhandled_data_type(V7Format, 0)[0] or V7Format) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(UstarFormat, 0)[0] or UstarFormat) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(GnuFormat, 0)[0] or GnuFormat):  #69 (line in Coconut source)
                pass  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                _coconut.match_must_be_total(fmt)  #69 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, UstarFormat, 'UstarFormat', 0)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(V7Format, _coconut.typing.cast(V7Format, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #71 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_3):  #71 (line in Coconut source)
            return bytes(8)  #71 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(UstarFormat, _coconut.typing.cast(UstarFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #72 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_4):  #72 (line in Coconut source)
            return b"ustar\x0000"  #72 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(GnuFormat, _coconut.typing.cast(GnuFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #73 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_5):  #73 (line in Coconut source)
            return b"ustar  \0"  #73 (line in Coconut source)


        raise _coconut.NotImplementedError  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_match_params('1 fmt', {"fmt": 'Format', "return": 'bytes'})  #69 (line in Coconut source)
    def _magic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not _coconut_match_check_2:  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, V7Format if TYPE_CHECKING or _coconut_type(V7Format) is _coconut_type else _coconut_checkable(V7Format)):  #71 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_2 = True  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #71 (line in Coconut source)
                        _coconut_match_check_2 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_23, V7Format, 'V7Format', 0, ())  #71 (line in Coconut source)
            if _coconut_match_check_2:  #71 (line in Coconut source)

                return bytes(8)  #71 (line in Coconut source)

        if not _coconut_match_check_2:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, UstarFormat if TYPE_CHECKING or _coconut_type(UstarFormat) is _coconut_type else _coconut_checkable(UstarFormat)):  #72 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, UstarFormat, 'UstarFormat', 0)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_2 = True  #72 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #72 (line in Coconut source)
                        _coconut_match_check_2 = None  #72 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_25, UstarFormat, 'UstarFormat', 0, ())  #72 (line in Coconut source)
            if _coconut_match_check_2:  #72 (line in Coconut source)

                return b"ustar\x0000"  #72 (line in Coconut source)

        if not _coconut_match_check_2:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, GnuFormat if TYPE_CHECKING or _coconut_type(GnuFormat) is _coconut_type else _coconut_checkable(GnuFormat)):  #73 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_2 = True  #73 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #73 (line in Coconut source)
                        _coconut_match_check_2 = None  #73 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_27, GnuFormat, 'GnuFormat', 0, ())  #73 (line in Coconut source)
            if _coconut_match_check_2:  #73 (line in Coconut source)

                return b"ustar  \0"  #73 (line in Coconut source)



        if not _coconut_match_check_2:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _magic', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #69 (line in Coconut source)




def _header(entry: GenEntry[T.Any, TarPath, LinkTarget]) -> bytes:  #76 (line in Coconut source)
    kind = _kind(entry.entryContent)  #77 (line in Coconut source)
    owner = entry.entryOwnership  #78 (line in Coconut source)
    before = (  #79 (line in Coconut source)
        _string(100, entry.entryTarPath.name)  #80 (line in Coconut source)
        + _number(8, entry.entryPermissions)  #81 (line in Coconut source)
        + _number(8, owner.ownerId)  #82 (line in Coconut source)
        + _number(8, owner.groupId)  #83 (line in Coconut source)
        + _number(12, kind.size)  #84 (line in Coconut source)
        + _number(12, entry.entryTime))  #85 (line in Coconut source)
    extended = (  #87 (line in Coconut source)
        _magic(entry.entryFormat)  #88 (line in Coconut source)
        + _text(32, owner.ownerName)  #89 (line in Coconut source)
        + _text(32, owner.groupName)  #90 (line in Coconut source)
        + _device(entry.entryFormat, kind.device)  #91 (line in Coconut source)
        + _string(155, entry.entryTarPath.prefix))  #92 (line in Coconut source)
    after = kind.code.encode("latin-1") + _string(100, kind.link) + (  #94 (line in Coconut source)
        b"" if entry.entryFormat == V7Format() else extended)  #95 (line in Coconut source)
    return (  #97 (line in Coconut source)
        before  #98 (line in Coconut source)
        + b"%06o\0 " % (sum(before) + 8 * 0x20 + sum(after))  #99 (line in Coconut source)
        + after.ljust(356, b"\0"))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #76 (line in Coconut source)


def _padded(content: bytes, size: int) -> bytes:  #104 (line in Coconut source)
    return content + bytes(-size % 512)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #104 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def _body(content: EntryContent, fmt: Format) -> bytes:  #107 (line in Coconut source)
        """What's after an entry's header."""  #107 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        if _coconut.isinstance(content, NormalFile):  #110 (line in Coconut source)
            _coconut_case_content_0 = _coconut.data_fields_tuple(_coconut.fields_of(NormalFile)(content))[0]  #110 (line in Coconut source)
            _coconut_case_size_2 = _coconut.data_fields_tuple(_coconut.fields_of(NormalFile)(content))[1]  #110 (line in Coconut source)
            return _padded(_coconut_case_content_0, _coconut_case_size_2)  #110 (line in Coconut source)
        if _coconut.isinstance(content, OtherEntryType):  #112 (line in Coconut source)
            code = _coconut.data_fields_tuple(_coconut.fields_of(OtherEntryType)(content))[0]  #112 (line in Coconut source)
            _coconut_case_content_1 = _coconut.data_fields_tuple(_coconut.fields_of(OtherEntryType)(content))[1]  #112 (line in Coconut source)
            _coconut_case_size_3 = _coconut.data_fields_tuple(_coconut.fields_of(OtherEntryType)(content))[2]  #112 (line in Coconut source)
            if code not in "KL" or fmt == GnuFormat():  #114 (line in Coconut source)
                return _padded(_coconut_case_content_1, _coconut_case_size_3)  #116 (line in Coconut source)
        if _coconut.isinstance(content, OtherEntryType):  #117 (line in Coconut source)
            raise ValueError("writeEntry: long names and links are a GNU extension")  #118 (line in Coconut source)
        return b""  #119 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('1 content, fmt', {"content": 'EntryContent', "fmt": 'Format', "return": 'bytes'})  #107 (line in Coconut source)
    def _body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """What's after an entry's header."""  #107 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #107 (line in Coconut source)
        if not TYPE_CHECKING:  #107 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_sentinel  #107 (line in Coconut source)
        if not _coconut_match_check_3:  #110 (line in Coconut source)
            if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, NormalFile if TYPE_CHECKING or _coconut_type(NormalFile) is _coconut_type else _coconut_checkable(NormalFile)):  #110 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_31[0]  #110 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_31[1]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_3 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #110 (line in Coconut source)
                        _coconut_match_check_3 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_30, NormalFile, 'NormalFile', 2, ())  #110 (line in Coconut source)
            if _coconut_match_check_3:  #110 (line in Coconut source)
                content = _coconut_match_set_name_content  #110 (line in Coconut source)
                size = _coconut_match_set_name_size  #110 (line in Coconut source)

                return _coconut_tail_call_of(_padded)(content, size)  #110 (line in Coconut source)

        if not _coconut_match_check_3:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fmt" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fmt")  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, OtherEntryType if TYPE_CHECKING or _coconut_type(  #111 (line in Coconut source)
                    OtherEntryType) is _coconut_type else _coconut_checkable(OtherEntryType)):  #112 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_32, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_33  #111 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_29[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_29[1]  #111 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_29[2]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_3 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #111 (line in Coconut source)
                        _coconut_match_check_3 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, OtherEntryType, 'OtherEntryType', 3, ())  #111 (line in Coconut source)
            if _coconut_match_check_3:  #111 (line in Coconut source)
                code = _coconut_match_set_name_code  #111 (line in Coconut source)
                content = _coconut_match_set_name_content  #111 (line in Coconut source)
                size = _coconut_match_set_name_size  #111 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #111 (line in Coconut source)
                if code not in "KL" or fmt == GnuFormat():  #114 (line in Coconut source)

                    return _coconut_tail_call_of(_padded)(content, size)  #116 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_3 = False  #111 (line in Coconut source)

        if not _coconut_match_check_3:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 2:  #117 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #117 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_match_temp_34 or _coconut.isinstance(_coconut_match_temp_34, OtherEntryType if TYPE_CHECKING or _coconut_type(OtherEntryType) is _coconut_type else _coconut_checkable(OtherEntryType))):  #117 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, OtherEntryType, 'OtherEntryType', 3) if TYPE_CHECKING or _coconut_match_temp_29 is not _coconut_match_temp_34 else _coconut_match_temp_34  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_3 = True  #117 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #117 (line in Coconut source)
                        _coconut_match_check_3 = None  #117 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_34, OtherEntryType, 'OtherEntryType', 3, ())  #117 (line in Coconut source)
            if _coconut_match_check_3:  #117 (line in Coconut source)

                raise ValueError("writeEntry: long names and links are a GNU extension")  #118 (line in Coconut source)

        if not _coconut_match_check_3:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2:  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_3 = True  #119 (line in Coconut source)
            if _coconut_match_check_3:  #119 (line in Coconut source)

                return b""  #119 (line in Coconut source)



        if not _coconut_match_check_3:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _body', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #107 (line in Coconut source)




def writeEntry(entry: Entry) -> bytes:  #122 (line in Coconut source)
    """
    writeEntry :: Entry -> ByteString
    """  #125 (line in Coconut source)
    return _header(entry) + _body(entry.entryContent, entry.entryFormat)  #126 (line in Coconut source)


#: writeTrailer :: ByteString
#: -- the end of an archive
if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeEntry)  #122 (line in Coconut source)


writeTrailer = bytes(1024)  #131 (line in Coconut source)


def write(entries: _coconut.typing.Iterable[Entry]) -> bytes:  #134 (line in Coconut source)
    """
    write :: [Entry] -> ByteString
    """  #137 (line in Coconut source)
    return b"".join(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: map(writeEntry, entries), lambda: [writeTrailer,]))))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #134 (line in Coconut source)


def _read_file(path: str, size: int) -> bytes:  #141 (line in Coconut source)
    with open(path, "rb") as file:  #142 (line in Coconut source)
        found = file.read()  #143 (line in Coconut source)
    if len(found) != size:  #144 (line in Coconut source)
        raise OSError(  #145 (line in Coconut source)
            f"defaultRead: File size changed, expecting {size}; got {len(found)}: {path}")  #146 (line in Coconut source)
    return found  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #141 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _with_file(content: T.Any) -> T.Any:  #151 (line in Coconut source)
        """Content whose file has been read."""  #151 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        if _coconut.isinstance(content, NormalFile):  #154 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(NormalFile)(content))[0]  #154 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(NormalFile)(content))[1]  #154 (line in Coconut source)
            return NormalFile(_read_file(path, size), size)  #154 (line in Coconut source)
        return content  #155 (line in Coconut source)


else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('0 content', {"content": 'T.Any', "return": 'T.Any'})  #151 (line in Coconut source)
    def _with_file(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """Content whose file has been read."""  #151 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if not _coconut_match_check_4:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, NormalFile if TYPE_CHECKING or _coconut_type(NormalFile) is _coconut_type else _coconut_checkable(NormalFile)):  #154 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_37[0]  #154 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_37[1]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_4 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #154 (line in Coconut source)
                        _coconut_match_check_4 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_36, NormalFile, 'NormalFile', 2, ())  #154 (line in Coconut source)
            if _coconut_match_check_4:  #154 (line in Coconut source)
                path = _coconut_match_set_name_path  #154 (line in Coconut source)
                size = _coconut_match_set_name_size  #154 (line in Coconut source)

                return _coconut_tail_call_of(NormalFile)(_read_file(path, size), size)  #154 (line in Coconut source)

        if not _coconut_match_check_4:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("content" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("content")  #155 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_38  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_4 = True  #155 (line in Coconut source)
            if _coconut_match_check_4:  #155 (line in Coconut source)
                content = _coconut_match_set_name_content  #155 (line in Coconut source)

                return content  #155 (line in Coconut source)



        if not _coconut_match_check_4:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_file', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #151 (line in Coconut source)




@_coconut_tco  #158 (line in Coconut source)
def _file_entry(entry: GenEntry[str, TarPath, LinkTarget]) -> bytes:  #158 (line in Coconut source)
    return _coconut_tail_call_of(writeEntry)(  #159 (line in Coconut source)
        T.cast(T.Any, entry._replace(entryContent=_with_file(entry.entryContent))))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_entry)  #158 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def writeEntry_(entry: GenEntry[str, TarPath, LinkTarget]) -> IO[bytes]:  #164 (line in Coconut source)
    """
    writeEntry' :: GenEntry OsPath TarPath LinkTarget -> IO ByteString
    -- an entry, reading its file (which is its content) now
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _file_entry(entry))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeEntry_)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def write_(entries: _coconut.typing.Iterable[GenEntry[str, TarPath, LinkTarget]]) -> IO[bytes]:  #172 (line in Coconut source)
    """
    write' :: [GenEntry OsPath TarPath LinkTarget] -> IO ByteString
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: b"".join(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: map(_file_entry, entries), lambda: [writeTrailer,])))))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write_)  #172 (line in Coconut source)


__all__ = [  #179 (line in Coconut source)
    "writeEntry",  #180 (line in Coconut source)
    "writeTrailer",  #181 (line in Coconut source)
    "write",  #182 (line in Coconut source)
    "writeEntry_",  #183 (line in Coconut source)
    "write_"]  #184 (line in Coconut source)
