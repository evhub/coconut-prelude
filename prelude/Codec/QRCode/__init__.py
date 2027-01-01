#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x924a6f8e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Codec/QRCode/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.QRCode (the qrcode-core package): makes QR codes.

    options = defaultQRCodeOptions(M())
    image = fromJust(encodeText(options, Utf8WithoutECI(), "https://www.haskell.org"))

    putStr(unlines(map("".join, toMatrix("  ", "██", image))))  # in a dark terminal
    savePngImage("haskell.png", toImage(4, 8, image))  # with JuicyPixels' toImage

A code needs an empty border of at least four squares on every side, to be
found. Text can be a str, or mk(text) if its case doesn't matter, so that it
can be encoded as capitals, which take less room.

Each function gives Nothing if what there is to encode can't be encoded that
way, or doesn't fit into the largest code allowed. (Haskell's Result, in
Codec.QRCode.Intermediate, is a Maybe here too.)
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



from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.Codec.QRCode.Internal import ErrorLevel  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import L  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import M  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Q  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import H  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Mask  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Mask0  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Mask1  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Mask2  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Mask3  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Mask4  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Mask5  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Mask6  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Mask7  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import TextEncoding  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Iso8859_1  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Utf8WithoutECI  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Utf8WithECI  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Iso8859_1OrUtf8WithoutECI  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import Iso8859_1OrUtf8WithECI  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import QRCodeOptions  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import defaultQRCodeOptions  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import isCI  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import toBinary  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import toNumeric  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import toString  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import QRImage  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import QRSegment  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import toList  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import toMatrix  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import fromIntermediate  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import toIntermediate  #20 (line in Coconut source)
from prelude.Codec.QRCode.Internal import alphanumeric as _alphanumeric  #28 (line in Coconut source)
from prelude.Codec.QRCode.Internal import automatic as _automatic  #29 (line in Coconut source)
from prelude.Codec.QRCode.Internal import binary as _binary  #30 (line in Coconut source)
from prelude.Codec.QRCode.Internal import kanji as _kanji  #31 (line in Coconut source)
from prelude.Codec.QRCode.Internal import mixed as _mixed  #32 (line in Coconut source)
from prelude.Codec.QRCode.Internal import numeric as _numeric  #33 (line in Coconut source)
from prelude.Codec.QRCode.Internal import text as _text  #34 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #35 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _made(options: QRCodeOptions, segment: Maybe[QRSegment]) -> Maybe[QRImage]:  #38 (line in Coconut source)
    return _coconut_tail_call_of(segment.__bind__(_coconut_partial(toIntermediate, options)).__fmap__)(fromIntermediate)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #38 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def encode(  #42 (line in Coconut source)
    options: QRCodeOptions,  #43 (line in Coconut source)
    encoding: TextEncoding,  #44 (line in Coconut source)
    s: _coconut.typing.Union[str, CI[str]]  #45 (line in Coconut source)
    ) -> Maybe[QRImage]:  #46 (line in Coconut source)
    """
    encode :: ToText a => QRCodeOptions -> TextEncoding -> a -> Maybe QRImage
    -- the smallest code, with each part of the text encoded in the best way
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(_made)(options, _mixed(encoding, s))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #42 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def encodeAutomatic(  #54 (line in Coconut source)
    options: QRCodeOptions,  #55 (line in Coconut source)
    encoding: TextEncoding,  #56 (line in Coconut source)
    s: _coconut.typing.Union[str, CI[str]]  #57 (line in Coconut source)
    ) -> Maybe[QRImage]:  #58 (line in Coconut source)
    """
    encodeAutomatic :: ToText a => QRCodeOptions -> TextEncoding -> a -> Maybe QRImage
    -- with all of the text encoded in one way
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(_made)(options, _automatic(encoding, s))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeAutomatic)  #54 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def encodeText(  #66 (line in Coconut source)
    options: QRCodeOptions,  #67 (line in Coconut source)
    encoding: TextEncoding,  #68 (line in Coconut source)
    s: _coconut.typing.Union[str, CI[str]]  #69 (line in Coconut source)
    ) -> Maybe[QRImage]:  #70 (line in Coconut source)
    """
    encodeText :: ToText a => QRCodeOptions -> TextEncoding -> a -> Maybe QRImage
    -- as bytes
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(_made)(options, _text(encoding, s))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeText)  #66 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def encodeBinary(options: QRCodeOptions, data_: _coconut.typing.Union[bytes, _coconut.typing.Iterable[int]]) -> Maybe[QRImage]:  #78 (line in Coconut source)
    """
    encodeBinary :: ToBinary a => QRCodeOptions -> a -> Maybe QRImage
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(toIntermediate(options, _binary(data_)).__fmap__)(fromIntermediate)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeBinary)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def encodeKanji(options: QRCodeOptions, s: _coconut.typing.Union[str, CI[str]]) -> Maybe[QRImage]:  #85 (line in Coconut source)
    """
    encodeKanji :: ToText a => QRCodeOptions -> a -> Maybe QRImage
    -- of only kanji, kana, and other characters with two bytes in Shift JIS
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(_made)(options, _kanji(s))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeKanji)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def encodeAlphanumeric(options: QRCodeOptions, s: _coconut.typing.Union[str, CI[str]]) -> Maybe[QRImage]:  #93 (line in Coconut source)
    """
    encodeAlphanumeric :: ToText a => QRCodeOptions -> a -> Maybe QRImage
    -- of only digits, capitals, spaces, and any of $%*+-./:
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_made)(options, _alphanumeric(s))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeAlphanumeric)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def encodeNumeric(options: QRCodeOptions, digits: _coconut.typing.Union[str, _coconut.typing.Sequence[int]]) -> Maybe[QRImage]:  #101 (line in Coconut source)
    """
    encodeNumeric :: ToNumeric a => QRCodeOptions -> a -> Maybe QRImage
    -- of only digits
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_made)(options, _numeric(digits))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeNumeric)  #101 (line in Coconut source)


__all__ = [  #109 (line in Coconut source)
    "encode",  #110 (line in Coconut source)
    "encodeAutomatic",  #111 (line in Coconut source)
    "encodeText",  #112 (line in Coconut source)
    "encodeBinary",  #113 (line in Coconut source)
    "encodeKanji",  #114 (line in Coconut source)
    "encodeAlphanumeric",  #115 (line in Coconut source)
    "encodeNumeric",  #116 (line in Coconut source)
    "QRCodeOptions", "defaultQRCodeOptions",  #117 (line in Coconut source)
    "ErrorLevel", "L", "M", "Q", "H",  #118 (line in Coconut source)
    "Mask", "Mask0", "Mask1", "Mask2", "Mask3", "Mask4", "Mask5", "Mask6", "Mask7",  #119 (line in Coconut source)
    "TextEncoding",  #120 (line in Coconut source)
    "Iso8859_1",  #121 (line in Coconut source)
    "Utf8WithoutECI",  #122 (line in Coconut source)
    "Utf8WithECI",  #123 (line in Coconut source)
    "Iso8859_1OrUtf8WithoutECI",  #124 (line in Coconut source)
    "Iso8859_1OrUtf8WithECI",  #125 (line in Coconut source)
    "toString", "isCI", "toNumeric", "toBinary",  #126 (line in Coconut source)
    "QRImage", "toList", "toMatrix"]  #127 (line in Coconut source)
