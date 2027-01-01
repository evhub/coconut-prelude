#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe1170539

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/Read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar.Read: a tar archive's entries, from its bytes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



import re as _re  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import BlockDevice  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import CharacterDevice  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Directory  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entries  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entry  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import EntryContent  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Format  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntry  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GnuFormat  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import HardLink  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import LinkTarget  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NamedPipe  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NormalFile  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import OtherEntryType  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Ownership  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import SymbolicLink  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import TarPath  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import UstarFormat  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import V7Format  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import unfoldEntries  #9 (line in Coconut source)


class FormatError(Exception):  #33 (line in Coconut source)
    """
    data FormatError
      = TruncatedArchive | ShortTrailer | BadTrailer | TrailingJunk | ChecksumIncorrect
      | NotTarFormat | UnrecognisedTarFormat | HeaderBadNumericEncoding
    """  #38 (line in Coconut source)
    _problem = ""  #39 (line in Coconut source)

    def __str__(self) -> str:  #41 (line in Coconut source)
        return self._problem  #41 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #43 (line in Coconut source)
        return type(self) is type(other)  #43 (line in Coconut source)


    def __hash__(self) -> int:  #45 (line in Coconut source)
        return hash(type(self))  #45 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #45 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)

class TruncatedArchive(FormatError):  #48 (line in Coconut source)
    """TruncatedArchive :: FormatError"""  #49 (line in Coconut source)
    _problem = "truncated tar archive"  #50 (line in Coconut source)


class ShortTrailer(FormatError):  #53 (line in Coconut source)
    """ShortTrailer :: FormatError"""  #54 (line in Coconut source)
    _problem = "short tar trailer"  #55 (line in Coconut source)


class BadTrailer(FormatError):  #58 (line in Coconut source)
    """BadTrailer :: FormatError"""  #59 (line in Coconut source)
    _problem = "bad tar trailer"  #60 (line in Coconut source)


class TrailingJunk(FormatError):  #63 (line in Coconut source)
    """TrailingJunk :: FormatError"""  #64 (line in Coconut source)
    _problem = "tar file has trailing junk"  #65 (line in Coconut source)


class ChecksumIncorrect(FormatError):  #68 (line in Coconut source)
    """ChecksumIncorrect :: FormatError"""  #69 (line in Coconut source)
    _problem = "tar checksum error"  #70 (line in Coconut source)


class NotTarFormat(FormatError):  #73 (line in Coconut source)
    """NotTarFormat :: FormatError"""  #74 (line in Coconut source)
    _problem = "data is not in tar format"  #75 (line in Coconut source)


class UnrecognisedTarFormat(FormatError):  #78 (line in Coconut source)
    """UnrecognisedTarFormat :: FormatError"""  #79 (line in Coconut source)
    _problem = "tar entry not in a recognised format"  #80 (line in Coconut source)


class HeaderBadNumericEncoding(FormatError):  #83 (line in Coconut source)
    """HeaderBadNumericEncoding :: FormatError"""  #84 (line in Coconut source)
    _problem = "tar header is malformed (bad numeric encoding)"  #85 (line in Coconut source)


# Headers:

_OCTAL = _re.compile(br" *([0-7]*)(?:[ \0].*)?", _re.DOTALL)  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _number(field: bytes) -> int:  #93 (line in Coconut source)
    """A number in octal, or (as GNU's tar has large ones) in binary."""  #94 (line in Coconut source)
    if field[0] == 0x80:  #95 (line in Coconut source)
        return _coconut_tail_call_of(int.from_bytes)(field[1:], "big")  #96 (line in Coconut source)
    if field[0] == 0xFF:  #97 (line in Coconut source)
        return _coconut_tail_call_of(int.from_bytes)(field, "big", signed=True)  #98 (line in Coconut source)
    found = _OCTAL.fullmatch(field)  #99 (line in Coconut source)
    if found is None:  #100 (line in Coconut source)
        raise HeaderBadNumericEncoding()  #101 (line in Coconut source)
    return int(found[1] or b"0", 8)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #93 (line in Coconut source)


def _string(field: bytes) -> bytes:  #105 (line in Coconut source)
    return field.partition(b"\0")[0]  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _text(field: bytes) -> str:  #108 (line in Coconut source)
    return _coconut_tail_call_of(_string(field).decode)("utf-8", "surrogateescape")  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #108 (line in Coconut source)


def _is_correct(header: bytes) -> bool:  #111 (line in Coconut source)
    try:  #112 (line in Coconut source)
        checksum = _number(header[148:156])  #113 (line in Coconut source)
    except HeaderBadNumericEncoding:  #114 (line in Coconut source)
        raise NotTarFormat() from None  #115 (line in Coconut source)
    return checksum == sum(header[:148]) + 8 * 0x20 + sum(header[156:])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_correct)  #111 (line in Coconut source)


_FORMATS: T.Dict[bytes, Format] = {  #119 (line in Coconut source)
    b"\0" * 8: V7Format(),  #120 (line in Coconut source)
    b"ustar\x0000": UstarFormat(),  #121 (line in Coconut source)
    b"ustar  \0": GnuFormat()}  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


def _checked_format(header: bytes) -> Format:  #126 (line in Coconut source)
    found = _FORMATS.get(header[257:265])  #127 (line in Coconut source)
    if _is_correct(header):  #128 (line in Coconut source)
        if found is None:  #129 (line in Coconut source)
            raise UnrecognisedTarFormat()  #130 (line in Coconut source)
        return found  #131 (line in Coconut source)
    raise NotTarFormat() if found is None else ChecksumIncorrect()  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_format)  #126 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _content_of(code: str, fmt: Format, header: bytes, content: bytes, size: int) -> EntryContent:  #135 (line in Coconut source)
        """What an entry is, by its type's code."""  #135 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        if (code == "\0" or code == "0"):  #144 (line in Coconut source)
            return NormalFile(content, size)  #144 (line in Coconut source)
        if code == "1":  #145 (line in Coconut source)
            return HardLink(LinkTarget(_string(header[157:257])))  #145 (line in Coconut source)
        if code == "2":  #146 (line in Coconut source)
            return SymbolicLink(LinkTarget(_string(header[157:257])))  #146 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(V7Format, _coconut.typing.cast(V7Format, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #147 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_0):  #147 (line in Coconut source)
            return OtherEntryType(code, content, size)  #147 (line in Coconut source)
        if code == "3":  #148 (line in Coconut source)
            return CharacterDevice(  #148 (line in Coconut source)
                _number(header[329:337]), _number(header[337:345]))  #149 (line in Coconut source)
        if code == "4":  #151 (line in Coconut source)
            return BlockDevice(  #151 (line in Coconut source)
                _number(header[329:337]), _number(header[337:345]))  #152 (line in Coconut source)
        if code == "5":  #154 (line in Coconut source)
            return Directory()  #154 (line in Coconut source)
        if code == "6":  #155 (line in Coconut source)
            return NamedPipe()  #155 (line in Coconut source)
        if code == "7":  #156 (line in Coconut source)
            return NormalFile(content, size)  #156 (line in Coconut source)
        return OtherEntryType(code, content, size)  #157 (line in Coconut source)


# Archives:

else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('2 code, fmt, header, content, size', {"code": 'str', "fmt": 'Format', "header": 'bytes', "content": 'bytes', "size": 'int', "return": 'EntryContent'})  #135 (line in Coconut source)
    def _content_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """What an entry is, by its type's code."""  #135 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
        if not _coconut_match_check_0:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("size" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #144 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("size")  #144 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_1  #144 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_2  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                _coconut_match_check_0 = False  #144 (line in Coconut source)
                if not _coconut_match_check_0:  #144 (line in Coconut source)
                    if _coconut_match_temp_0 == "\0":  #144 (line in Coconut source)
                        _coconut_match_check_0 = True  #144 (line in Coconut source)

                if not _coconut_match_check_0:  #144 (line in Coconut source)
                    if _coconut_match_temp_0 == "0":  #144 (line in Coconut source)
                        _coconut_match_check_0 = True  #144 (line in Coconut source)

            if _coconut_match_check_0:  #144 (line in Coconut source)
                content = _coconut_match_set_name_content  #144 (line in Coconut source)
                size = _coconut_match_set_name_size  #144 (line in Coconut source)

                return _coconut_tail_call_of(NormalFile)(content, size)  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("header" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                if _coconut_match_args[0] == "1":  #145 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[2]  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                header = _coconut_match_set_name_header  #145 (line in Coconut source)

                return _coconut_tail_call_of(HardLink)(LinkTarget(_string(header[157:257])))  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("header" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                if _coconut_match_args[0] == "2":  #146 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[2]  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                header = _coconut_match_set_name_header  #146 (line in Coconut source)

                return _coconut_tail_call_of(SymbolicLink)(LinkTarget(_string(header[157:257])))  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("code" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("size" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #147 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #147 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("size")  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, V7Format if TYPE_CHECKING or _coconut_type(V7Format) is _coconut_type else _coconut_checkable(V7Format)):  #147 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_3, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_4  #147 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_5  #147 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_0 = True  #147 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #147 (line in Coconut source)
                        _coconut_match_check_0 = None  #147 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, V7Format, 'V7Format', 0, ())  #147 (line in Coconut source)
            if _coconut_match_check_0:  #147 (line in Coconut source)
                code = _coconut_match_set_name_code  #147 (line in Coconut source)
                content = _coconut_match_set_name_content  #147 (line in Coconut source)
                size = _coconut_match_set_name_size  #147 (line in Coconut source)

                return _coconut_tail_call_of(OtherEntryType)(code, content, size)  #147 (line in Coconut source)

        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("header" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                if _coconut_match_args[0] == "3":  #148 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[2]  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                header = _coconut_match_set_name_header  #148 (line in Coconut source)

                return _coconut_tail_call_of(CharacterDevice)(  #148 (line in Coconut source)
                    _number(header[329:337]), _number(header[337:345]))  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("header" not in _coconut_match_kwargs):  #151 (line in Coconut source)
                if _coconut_match_args[0] == "4":  #151 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[2]  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                header = _coconut_match_set_name_header  #151 (line in Coconut source)

                return _coconut_tail_call_of(BlockDevice)(  #151 (line in Coconut source)
                    _number(header[329:337]), _number(header[337:345]))  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 5:  #154 (line in Coconut source)
                if _coconut_match_args[0] == "5":  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)

                return _coconut_tail_call_of(Directory)()  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 5:  #155 (line in Coconut source)
                if _coconut_match_args[0] == "6":  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)

                return _coconut_tail_call_of(NamedPipe)()  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("size" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                if _coconut_match_args[0] == "7":  #156 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #156 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("size")  #156 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_7  #156 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_8  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                content = _coconut_match_set_name_content  #156 (line in Coconut source)
                size = _coconut_match_set_name_size  #156 (line in Coconut source)

                return _coconut_tail_call_of(NormalFile)(content, size)  #156 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("code" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("size" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #157 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("size")  #157 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_9  #157 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_10  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                code = _coconut_match_set_name_code  #157 (line in Coconut source)
                content = _coconut_match_set_name_content  #157 (line in Coconut source)
                size = _coconut_match_set_name_size  #157 (line in Coconut source)

                return _coconut_tail_call_of(OtherEntryType)(code, content, size)  #157 (line in Coconut source)





        if not _coconut_match_check_0:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _content_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #135 (line in Coconut source)




if TYPE_CHECKING:  #162 (line in Coconut source)
    _Take = _coconut.TypeAliasType("_Take", '_coconut.typing.Callable[[int, _coconut.typing.Optional[int]], bytes]')  # type: _coconut.typing.TypeAlias  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    _Take = _coconut_type_alias('_Take', '_coconut.typing.Callable[[int, _coconut.typing.Optional[int]], bytes]', _coconut.globals())  #162 (line in Coconut source)



def _entry_at(take: _Take, offset: int) -> (_coconut.typing.Tuple[Entry, int]):  #165 (line in Coconut source)
    """The entry whose header is at offset, and where the next one is."""  #166 (line in Coconut source)
    header = take(offset, 512)  #167 (line in Coconut source)
    fmt = _checked_format(header)  #168 (line in Coconut source)
    size = _number(header[124:136])  #169 (line in Coconut source)
    entry = GenEntry(  #170 (line in Coconut source)
        TarPath(_string(header[:100]), _string(header[345:500])),  #171 (line in Coconut source)
        _content_of(chr(header[156]), fmt, header, take(offset + 512, size), size),  #172 (line in Coconut source)
        _number(header[100:108]),  #173 (line in Coconut source)
        Ownership(  #174 (line in Coconut source)
            _text(header[265:297]),  #175 (line in Coconut source)
            _text(header[297:329]),  #176 (line in Coconut source)
            _number(header[108:116]),  #177 (line in Coconut source)
            _number(header[116:124])),  #178 (line in Coconut source)
        _number(header[136:148]),  #180 (line in Coconut source)
        fmt)  #181 (line in Coconut source)
    return (entry, offset + 512 + (size + 511) // 512 * 512)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry_at)  #165 (line in Coconut source)


def _check_end(take: _Take, offset: int) -> None:  #186 (line in Coconut source)
    """Checks that there's only a second empty block, and then nothing."""  #187 (line in Coconut source)
    block = take(offset, 512)  #188 (line in Coconut source)
    if len(block) < 512:  #189 (line in Coconut source)
        raise ShortTrailer()  #190 (line in Coconut source)
    if any(block):  #191 (line in Coconut source)
        raise BadTrailer()  #192 (line in Coconut source)
    if take(offset + 512, None).strip(b"\0"):  #193 (line in Coconut source)
        raise TrailingJunk()  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_end)  #186 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _next_at(take: _Take, offset: int) -> Maybe[(_coconut.typing.Tuple[Entry, int])]:  #197 (line in Coconut source)
    header = take(offset, 512)  #198 (line in Coconut source)
    if len(header) < 512:  #199 (line in Coconut source)
        raise TruncatedArchive()  #200 (line in Coconut source)
    if any(header):  #201 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_entry_at(take, offset))  #202 (line in Coconut source)
    _check_end(take, offset + 512)  #203 (line in Coconut source)
    return nothing  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_at)  #197 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _or_error(take: _Take, offset: int) -> Either[FormatError, Maybe[(_coconut.typing.Tuple[Entry, int])]]:  #207 (line in Coconut source)
    try:  #208 (line in Coconut source)
        return Right(_next_at(take, offset))  #209 (line in Coconut source)
    except FormatError as error:  #210 (line in Coconut source)
        return _coconut_tail_call_of(Left)(error)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_error)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def readFrom(take: _Take) -> Entries[FormatError]:  #214 (line in Coconut source)
    """The entries in something whose bytes take gives, from an offset."""  #215 (line in Coconut source)
    return _coconut_tail_call_of(unfoldEntries)(_coconut_partial(_or_error, take), 0)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFrom)  #214 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def read(archive: bytes) -> Entries[FormatError]:  #219 (line in Coconut source)
    """
    read :: ByteString -> Entries FormatError
    -- the entries in an archive, each of which is read when it's needed
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(readFrom)(lambda offset, size: archive[offset:None if size is None else offset + size])  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def takeFrom(handle: T.Any, offset: int, size: _coconut.typing.Optional[int]) -> bytes:  #227 (line in Coconut source)
    """Reads bytes from a place in a file, for readFrom."""  #228 (line in Coconut source)
    handle.seek(offset)  #229 (line in Coconut source)
    if size is None:  #230 (line in Coconut source)
        return _coconut_tail_call_of(handle.read)()  #230 (line in Coconut source)
    return _coconut_tail_call_of(handle.read)(size)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeFrom)  #227 (line in Coconut source)


__all__ = [  #233 (line in Coconut source)
    "FormatError",  #234 (line in Coconut source)
    "TruncatedArchive",  #235 (line in Coconut source)
    "ShortTrailer",  #236 (line in Coconut source)
    "BadTrailer",  #237 (line in Coconut source)
    "TrailingJunk",  #238 (line in Coconut source)
    "ChecksumIncorrect",  #239 (line in Coconut source)
    "NotTarFormat",  #240 (line in Coconut source)
    "UnrecognisedTarFormat",  #241 (line in Coconut source)
    "HeaderBadNumericEncoding",  #242 (line in Coconut source)
    "readFrom",  #243 (line in Coconut source)
    "read",  #244 (line in Coconut source)
    "takeFrom"]  #245 (line in Coconut source)
