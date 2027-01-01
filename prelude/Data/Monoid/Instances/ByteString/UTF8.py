#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb2029b35

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../../prelude-source/Data/Monoid/Instances/ByteString/UTF8.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid.Instances.ByteString.UTF8: bytes as a TextualMonoid (from the
monoid-subclasses package).

Its factors are the characters that the bytes stand for in UTF-8, and any bytes in
between that don't stand for one, which stay as they are:
    text = ByteStringUTF8("né\\n".encode() + bytes([255]))
    length(text) == 4 and find(.isspace(), text) == Just("\\n")
decode is for text that arrives in pieces, which might end inside of a character:
    decode(b"n" + "é".encode()[:1]) == (ByteStringUTF8(b"n"), "é".encode()[:1])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



import re as _re  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.show import show  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.Monoid.Internal import commonPrefix  #18 (line in Coconut source)
from prelude.Data.Monoid.Internal import factors  #18 (line in Coconut source)
from prelude.Data.Monoid.Internal import stripPrefix  #18 (line in Coconut source)
from prelude.Data.Monoid.Textual import foldr  #19 (line in Coconut source)


#: a character of ASCII, or a byte that isn't, with the ones after it that go on from another
_FACTOR = _re.compile(br"[\x00-\x7f]|[\x80-\xff][\x80-\xbf]*")  #23 (line in Coconut source)


def _decoded(bs: bytes) -> _coconut.typing.Optional[str]:  #26 (line in Coconut source)
    """The one character that some bytes stand for, or None."""  #27 (line in Coconut source)
    _coconut_where_text_0 = safe_call(bs.decode).result_or(None)  #29 (line in Coconut source)


    return _coconut_where_text_0 if _coconut_where_text_0 is not None and len(_coconut_where_text_0) == 1 else None  #28 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #26 (line in Coconut source)


class ByteStringUTF8(_coconut.NamedTuple("ByteStringUTF8", [("getBytes", 'bytes')])):  #32 (line in Coconut source)
    """
    newtype ByteStringUTF8 = ByteStringUTF8 ByteString
    -- bytes that are mostly text in UTF-8
    """  #36 (line in Coconut source)

    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('getBytes',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        getBytes: bytes  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBytes,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __mappend__(self, other: ByteStringUTF8) -> ByteStringUTF8:  #38 (line in Coconut source)
        return ByteStringUTF8(self.getBytes + other.getBytes)  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __mempty__() -> ByteStringUTF8:  #42 (line in Coconut source)
        return ByteStringUTF8(b"")  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __fromString__(s: str) -> ByteStringUTF8:  #45 (line in Coconut source)
        return ByteStringUTF8(s.encode())  #45 (line in Coconut source)


    def __null__(self) -> bool:  #47 (line in Coconut source)
        return not self.getBytes  #47 (line in Coconut source)


    def __factors__(self) -> T.List[ByteStringUTF8]:  #49 (line in Coconut source)
        return [ByteStringUTF8(part) for part in _FACTOR.findall(self.getBytes)]  #50 (line in Coconut source)


    def __length__(self) -> int:  #52 (line in Coconut source)
        return len(_FACTOR.findall(self.getBytes))  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __stripPrefix__(self, x: ByteStringUTF8) -> Maybe[ByteStringUTF8]:  #54 (line in Coconut source)
        return _coconut_tail_call_of(stripPrefix(self.getBytes, x.getBytes).__fmap__)(ByteStringUTF8)  #55 (line in Coconut source)


    def __commonPrefix__(self, y: ByteStringUTF8) -> ByteStringUTF8:  #57 (line in Coconut source)
        return ByteStringUTF8(commonPrefix(self.getBytes, y.getBytes))  #58 (line in Coconut source)


    def __singleton__(self, c: str) -> ByteStringUTF8:  #60 (line in Coconut source)
        return ByteStringUTF8(c.encode())  #60 (line in Coconut source)


    def __fromText__(self, text: str) -> ByteStringUTF8:  #62 (line in Coconut source)
        return ByteStringUTF8(text.encode())  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __characterPrefix__(self) -> Maybe[str]:  #64 (line in Coconut source)
        _coconut_where_first_0 = _FACTOR.match(self.getBytes)  #66 (line in Coconut source)
        _coconut_where_c_0 = _decoded(_coconut_where_first_0.group()) if _coconut_where_first_0 else None  #67 (line in Coconut source)

        if _coconut_where_c_0 is None:  #65 (line in Coconut source)
            return nothing  #65 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_c_0)  #65 (line in Coconut source)


    def __show__(self) -> str:  #69 (line in Coconut source)
        """In quotes, as Haskell does it: with decimal escapes, and lists of the bytes that aren't text."""  #70 (line in Coconut source)
        return '"' + foldr(_shown_bytes, _shown_char, '"', self)  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBytes',))  #71 (line in Coconut source)

def _shown_bytes(part: ByteStringUTF8, rest: str) -> str:  #74 (line in Coconut source)
    return "\\" + show(list(part.getBytes)) + rest  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_bytes)  #74 (line in Coconut source)


def _shown_char(c: str, rest: str) -> str:  #78 (line in Coconut source)
    return (c + rest  #79 (line in Coconut source)
        if c.isprintable()  #80 (line in Coconut source)
        else f"\\{ord(c)}\\&{rest}"  #81 (line in Coconut source)
        if rest[0].isdigit()  #82 (line in Coconut source)
        else f"\\{ord(c)}{rest}")  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_char)  #78 (line in Coconut source)


def decode(bs: bytes) -> (_coconut.typing.Tuple[ByteStringUTF8, bytes]):  #87 (line in Coconut source)
    """
    decode :: ByteString -> (ByteStringUTF8, ByteString)
    -- the bytes that are complete, and the ones at the end that could be the start of a
    --  character, to put before the next ones
    """  #92 (line in Coconut source)
    parts = factors(ByteStringUTF8(bs))  #93 (line in Coconut source)
    if not parts or bs[-1] < 0x80:  #94 (line in Coconut source)
        return ByteStringUTF8(bs), b""  #95 (line in Coconut source)
    last = parts[-1].getBytes  #96 (line in Coconut source)
    # (bytes after a character that go on from nothing won't be one, whatever comes next)
    if last[0] < 0xc0 and len(parts) > 1 or any((_decoded(last[:n]) for n in (2, 3, 4))):  #98 (line in Coconut source)
        return ByteStringUTF8(bs), b""  #99 (line in Coconut source)
    return ByteStringUTF8(bs[:len(bs) - len(last)]), last  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #87 (line in Coconut source)


__all__ = ["ByteStringUTF8", "decode"]  #103 (line in Coconut source)
