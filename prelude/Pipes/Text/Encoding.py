#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfb3434bc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Pipes/Text/Encoding.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Text.Encoding: text in pieces, from and to bytes in pieces, which can
end in the middle of a character.

    text = decodeUtf8(PB.fromHandle(handle))  # returns the rest of the bytes

    zoom(utf8, drawChar)  # a Pipes.Parse parser of bytes

A decoder goes on for as long as it can. What it returns starts with the first
bytes that are invalid, if there are any; otherwise it's empty. eof says which.
"""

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



import codecs as _codecs  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.chunks import _some  #16 (line in Coconut source)
from prelude.base.chunks import _span  #16 (line in Coconut source)
from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import seqM  #17 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.base.types import either  #18 (line in Coconut source)
from prelude.Control.Lens import view  #19 (line in Coconut source)
from prelude.Control.Lens.Lens import Lens  #20 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #20 (line in Coconut source)
from prelude.Pipes import Producer  #21 (line in Coconut source)
from prelude.Pipes import connect  #21 (line in Coconut source)
from prelude.Pipes import yield_  #21 (line in Coconut source)
from prelude.Pipes import _Return  #21 (line in Coconut source)
from prelude.Pipes import _next  #21 (line in Coconut source)
import prelude.Pipes.Prelude as P  #22 (line in Coconut source)


#: type Codec = forall m r . Monad m => Lens' (Producer ByteString m r) (Producer Text m (Producer ByteString m r))
if TYPE_CHECKING:  #26 (line in Coconut source)
    Codec = _coconut.TypeAliasType("Codec", 'Lens')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    Codec = _coconut_type_alias('Codec', 'Lens', _coconut.globals())  #26 (line in Coconut source)



@_coconut_tco  #29 (line in Coconut source)
def decode(codec: Codec, p: Producer[bytes, T.Any]) -> Producer[str, T.Any]:  #29 (line in Coconut source)
    """
    decode :: ((b -> Constant b b) -> (a -> Constant b a)) -> a -> b
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(view)(codec, p)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #29 (line in Coconut source)


def _decoded(name: str, bs: bytes) -> (_coconut.typing.Tuple[str, int, bool]):  #36 (line in Coconut source)
    """What can be decoded, how many bytes that is, and if the rest is invalid."""  #37 (line in Coconut source)
    convert = getattr(_codecs, f"{name}_decode")  #38 (line in Coconut source)
    result = safe_call(convert, bs, "strict", False)  #39 (line in Coconut source)
    _coconut_case_match_to_0 = result.error  #40 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #41 (line in Coconut source)
        err = _coconut.unmatched  #41 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, UnicodeDecodeError):  #41 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_case_match_to_0  #41 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, UnicodeDecodeError, 'UnicodeDecodeError', 0)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #41 (line in Coconut source)
            _coconut_case_match_check_0 = True  #41 (line in Coconut source)
    if _coconut_case_match_check_0:  #41 (line in Coconut source)
        err = _coconut_match_set_name_err  #41 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #41 (line in Coconut source)
        return (*convert(bs[:err.start], "strict", False), True)  #42 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
        return (*result.unwrap(), False)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #36 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _decode_stream(  #47 (line in Coconut source)
    name: str,  #48 (line in Coconut source)
    held: bytes,  #49 (line in Coconut source)
    p: Producer[bytes, T.Any]  #50 (line in Coconut source)
    ) -> Producer[str, Producer[bytes, T.Any]]:  #51 (line in Coconut source)
    """held is the start of a character that came before p."""  #52 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_next(p), (lambda found: (  #53 (line in Coconut source)
        _decode_chunk(name, held + found.x[0], found.x[1])  #54 (line in Coconut source)
        if (isinstance)(found, Right)  #55 (line in Coconut source)
        # (what's held gets lost in Haskell)
        else _Return(_some(held).__fmap__(const(found.x))))))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_stream)  #47 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def _decode_chunk(  #61 (line in Coconut source)
    name: str,  #62 (line in Coconut source)
    bs: bytes,  #63 (line in Coconut source)
    rest: Producer[bytes, T.Any]  #64 (line in Coconut source)
    ) -> Producer[str, Producer[bytes, T.Any]]:  #65 (line in Coconut source)
    _coconut_where_text_0, _coconut_where_n_0, _coconut_where_invalid_0 = _decoded(name, bs)  #70 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_some(_coconut_where_text_0), (lambda _: (  #66 (line in Coconut source)
        _Return((seqM)(yield_(bs[_coconut_where_n_0:]), rest)) if  #67 (line in Coconut source)
        _coconut_where_invalid_0 else _decode_stream(name, bs[_coconut_where_n_0:], rest))))  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_chunk)  #61 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _codec(name: str, encoding: str) -> Codec:  #73 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(  #73 (line in Coconut source)
        _decode_stream, name, b""),  #74 (line in Coconut source)
        lambda _, p: (bind)(connect(p, P.map(_coconut.operator.methodcaller("encode", encoding))), ident))  #75 (line in Coconut source)


#: decodeUtf8 :: Monad m => Producer ByteString m r -> Producer Text m (Producer ByteString m r)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_codec)  #73 (line in Coconut source)


decodeUtf8: _coconut.typing.Callable[[Producer[bytes, T.Any]], Producer[str, T.Any]] = (  #80 (line in Coconut source)
    _coconut_partial(_decode_stream, "utf_8", b""))  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)

#: decodeUtf8Pure :: Monad m => Producer ByteString m r -> Producer Text m (Producer ByteString m r)
decodeUtf8Pure = decodeUtf8  #85 (line in Coconut source)

#: decodeUtf16LE :: Monad m => Producer ByteString m r -> Producer Text m (Producer ByteString m r)
decodeUtf16LE: _coconut.typing.Callable[[Producer[bytes, T.Any]], Producer[str, T.Any]] = (  #88 (line in Coconut source)
    _coconut_partial(_decode_stream, "utf_16_le", b""))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)

#: decodeUtf16BE :: Monad m => Producer ByteString m r -> Producer Text m (Producer ByteString m r)
decodeUtf16BE: _coconut.typing.Callable[[Producer[bytes, T.Any]], Producer[str, T.Any]] = (  #93 (line in Coconut source)
    _coconut_partial(_decode_stream, "utf_16_be", b""))  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)

#: decodeUtf32LE :: Monad m => Producer ByteString m r -> Producer Text m (Producer ByteString m r)
decodeUtf32LE: _coconut.typing.Callable[[Producer[bytes, T.Any]], Producer[str, T.Any]] = (  #98 (line in Coconut source)
    _coconut_partial(_decode_stream, "utf_32_le", b""))  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)

#: decodeUtf32BE :: Monad m => Producer ByteString m r -> Producer Text m (Producer ByteString m r)
decodeUtf32BE: _coconut.typing.Callable[[Producer[bytes, T.Any]], Producer[str, T.Any]] = (  #103 (line in Coconut source)
    _coconut_partial(_decode_stream, "utf_32_be", b""))  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)

#: utf8 :: Codec
utf8: Codec = _codec("utf_8", "utf-8")  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)

#: utf8Pure :: Codec
utf8Pure: Codec = utf8  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)

#: utf16LE :: Codec
utf16LE: Codec = _codec("utf_16_le", "utf-16-le")  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)

#: utf16BE :: Codec
utf16BE: Codec = _codec("utf_16_be", "utf-16-be")  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)

#: utf32LE :: Codec
utf32LE: Codec = _codec("utf_32_le", "utf-32-le")  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: utf32BE :: Codec
utf32BE: Codec = _codec("utf_32_be", "utf-32-be")  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _ended(p: Producer[bytes, T.Any]) -> Producer[T.Any, T.Any]:  #126 (line in Coconut source)
    """A Left of what's left of p, or a Right of its result if nothing is."""  #127 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_next(p), (lambda found: (  #128 (line in Coconut source)
        _Return(Right(found.x)) if (isinstance)(found, Left)  #129 (line in Coconut source)
        else _Return(Left((seqM)(yield_(found.x[0]), found.x[1]))) if found.x[0]  #130 (line in Coconut source)
        else _ended(found.x[1]))))  #131 (line in Coconut source)


#: eof :: (Monad m, Monad (t m), MonadTrans t) => Lens' (t m (Producer ByteString m r)) (t m (Either (Producer ByteString m r) r))
#: -- changes what a decoder returns to a Left of what's left, or a Right of the
#: --  result if it has decoded everything
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #126 (line in Coconut source)


eof: Lens = lens(  #138 (line in Coconut source)
    (_coconut_complex_partial(bind, {1: _ended}, 2, ())), lambda _, decoded: decoded.__fmap__(_coconut_partial(either, ident, _Return)))  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def encodeUtf8(text: str) -> Producer[bytes, Unit]:  #143 (line in Coconut source)
    """
    encodeUtf8 :: Monad m => Text -> Producer' ByteString m ()
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(yield_)(text.encode("utf-8"))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf8)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def encodeUtf16LE(text: str) -> Producer[bytes, Unit]:  #150 (line in Coconut source)
    """
    encodeUtf16LE :: Monad m => Text -> Producer' ByteString m ()
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(yield_)(text.encode("utf-16-le"))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf16LE)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def encodeUtf16BE(text: str) -> Producer[bytes, Unit]:  #157 (line in Coconut source)
    """
    encodeUtf16BE :: Monad m => Text -> Producer' ByteString m ()
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(yield_)(text.encode("utf-16-be"))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf16BE)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def encodeUtf32LE(text: str) -> Producer[bytes, Unit]:  #164 (line in Coconut source)
    """
    encodeUtf32LE :: Monad m => Text -> Producer' ByteString m ()
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(yield_)(text.encode("utf-32-le"))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf32LE)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def encodeUtf32BE(text: str) -> Producer[bytes, Unit]:  #171 (line in Coconut source)
    """
    encodeUtf32BE :: Monad m => Text -> Producer' ByteString m ()
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(yield_)(text.encode("utf-32-be"))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf32BE)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def encodeAscii(p: Producer[str, T.Any]) -> Producer[bytes, Producer[str, T.Any]]:  #178 (line in Coconut source)
    """
    encodeAscii :: Monad m => Producer Text m r -> Producer ByteString m (Producer Text m r)
    -- until there's something else, which the producer it returns starts with
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(connect)(_span((_coconut_complex_partial(_coconut.operator.le, {1: "\x7f"}, 2, ())), p), P.map(((lambda _coconut_obj: _coconut_obj.encode("ascii")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "ascii"))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeAscii)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def decodeAscii(p: Producer[bytes, T.Any]) -> Producer[str, Producer[bytes, T.Any]]:  #186 (line in Coconut source)
    """
    decodeAscii :: Monad m => Producer ByteString m r -> Producer Text m (Producer ByteString m r)
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(connect)(_span((_coconut_complex_partial(_coconut.operator.le, {1: 0x7F}, 2, ())), p), P.map(((lambda _coconut_obj: _coconut_obj.decode("ascii")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "ascii"))))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAscii)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def encodeIso8859_1(p: Producer[str, T.Any]) -> Producer[bytes, Producer[str, T.Any]]:  #193 (line in Coconut source)
    """
    encodeIso8859_1 :: Monad m => Producer Text m r -> Producer ByteString m (Producer Text m r)
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(connect)(_span((_coconut_complex_partial(_coconut.operator.le, {1: "\xff"}, 2, ())), p), P.map(((lambda _coconut_obj: _coconut_obj.encode("latin-1")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "latin-1"))))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeIso8859_1)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def decodeIso8859_1(p: Producer[bytes, T.Any]) -> Producer[str, Producer[bytes, T.Any]]:  #200 (line in Coconut source)
    """
    decodeIso8859_1 :: Monad m => Producer ByteString m r -> Producer Text m (Producer ByteString m r)
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(connect(p, P.map(((lambda _coconut_obj: _coconut_obj.decode("latin-1")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "latin-1")))).__fmap__)(_Return)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeIso8859_1)  #200 (line in Coconut source)


__all__ = [  #207 (line in Coconut source)
    "Codec",  #208 (line in Coconut source)
    "decode",  #209 (line in Coconut source)
    "eof",  #210 (line in Coconut source)
    "utf8",  #211 (line in Coconut source)
    "utf8Pure",  #212 (line in Coconut source)
    "utf16LE",  #213 (line in Coconut source)
    "utf16BE",  #214 (line in Coconut source)
    "utf32LE",  #215 (line in Coconut source)
    "utf32BE",  #216 (line in Coconut source)
    "decodeUtf8",  #217 (line in Coconut source)
    "decodeUtf8Pure",  #218 (line in Coconut source)
    "decodeUtf16LE",  #219 (line in Coconut source)
    "decodeUtf16BE",  #220 (line in Coconut source)
    "decodeUtf32LE",  #221 (line in Coconut source)
    "decodeUtf32BE",  #222 (line in Coconut source)
    "encodeUtf8",  #223 (line in Coconut source)
    "encodeUtf16LE",  #224 (line in Coconut source)
    "encodeUtf16BE",  #225 (line in Coconut source)
    "encodeUtf32LE",  #226 (line in Coconut source)
    "encodeUtf32BE",  #227 (line in Coconut source)
    "encodeAscii",  #228 (line in Coconut source)
    "decodeAscii",  #229 (line in Coconut source)
    "encodeIso8859_1",  #230 (line in Coconut source)
    "decodeIso8859_1"]  #231 (line in Coconut source)
