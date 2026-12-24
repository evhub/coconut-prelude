#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb04d0ff

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Data/Conduit/Text.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Conduit.Text (from the conduit-extra package): streams of text. Import it
qualified. Most of these are also in Data.Conduit.Combinators; what this adds is
encodings other than UTF-8, and going through the lines of a stream one by one,
each as a stream of its own.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)
import codecs as _codecs  #9 (line in Coconut source)

import prelude.Data.Conduit.Binary as _B  #11 (line in Coconut source)
import prelude.Data.Conduit.Combinators as _C  #12 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #14 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #15 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #15 (line in Coconut source)
from prelude.Data.Conduit import Sink  #15 (line in Coconut source)
from prelude.Data.Conduit import fuse  #15 (line in Coconut source)
from prelude.Data.Conduit import leftover  #15 (line in Coconut source)
from prelude.Data.Conduit import _Action  #15 (line in Coconut source)
from prelude.Data.Conduit import _await_with  #15 (line in Coconut source)
from prelude.Data.Conduit import _done  #15 (line in Coconut source)
from prelude.Data.Conduit import _Return  #15 (line in Coconut source)
from prelude.Data.Conduit import _Then  #15 (line in Coconut source)
from prelude.Data.Conduit import _Under  #15 (line in Coconut source)
from prelude.Data.Conduit import _Yield  #15 (line in Coconut source)
from prelude.Data.Conduit.Combinators import decodeUtf8  # NOQA (some are re-exported)  #29 (line in Coconut source)
from prelude.Data.Conduit.Combinators import decodeUtf8Lenient  # NOQA (some are re-exported)  #29 (line in Coconut source)
from prelude.Data.Conduit.Combinators import encodeUtf8  # NOQA (some are re-exported)  #29 (line in Coconut source)
from prelude.Data.Conduit.Combinators import peekE  # NOQA (some are re-exported)  #29 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkNull  # NOQA (some are re-exported)  #29 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _leave  # NOQA (some are re-exported)  #29 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _run  # NOQA (some are re-exported)  #29 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _run_length  # NOQA (some are re-exported)  #29 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _then  # NOQA (some are re-exported)  #29 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _yield_chunk  # NOQA (some are re-exported)  #29 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    _Conduit = _coconut.TypeAliasType("_Conduit", 'ConduitT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _Conduit = _coconut_type_alias('_Conduit', 'ConduitT[T.Any, T.Any, T.Any]', _coconut.globals())  #42 (line in Coconut source)


take = _C.takeE  #44 (line in Coconut source)
drop = _C.dropE  #45 (line in Coconut source)
takeWhile = _C.takeWhileE  #46 (line in Coconut source)
dropWhile = _C.dropWhileE  #47 (line in Coconut source)
lines = _C.linesUnbounded  #48 (line in Coconut source)


class Codec(_coconut.typing.NamedTuple("Codec", [("name", 'str'), ("encoder", '_coconut.typing.Callable[[str], bytes]'), ("decoder", '_coconut.typing.Callable[[bytes, bool], (_coconut.typing.Tuple[str, int])]')])):  #51 (line in Coconut source)
    """
    data Codec
    -- an encoding: encoder(text), and decoder(bs, at_end), which gives the
    --  text and how many bytes it was
    """  #56 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('name', 'encoder', 'decoder')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        name: str  #51 (line in Coconut source)
        encoder: _coconut.typing.Callable[[str], bytes]  #51 (line in Coconut source)
        decoder: _coconut.typing.Callable[[bytes, bool], (_coconut.typing.Tuple[str, int])]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, encoder, decoder,) = _coconut.data_field_getters(3)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    def __show__(self) -> str:  #57 (line in Coconut source)
        return f'Codec "{self.name}"'  #57 (line in Coconut source)

    def __repr__(self) -> str:  #58 (line in Coconut source)
        return f"<Codec {self.name}>"  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'encoder', 'decoder'))  #58 (line in Coconut source)

class TextException(Exception):  #61 (line in Coconut source)
    """
    data TextException = NewDecodeException Text Int ByteString | EncodeException Codec Char | LengthExceeded Int
    -- the base class of this module's exceptions
    """  #65 (line in Coconut source)


class NewDecodeException(TextException):  #68 (line in Coconut source)
    """
    NewDecodeException :: Text -> Int -> ByteString -> TextException
    -- the name of the encoding, how far into the stream the invalid bytes are,
    --  and the first few of them
    """  #73 (line in Coconut source)
    def __str__(self) -> str:  # NOQA  #74 (line in Coconut source)
        return (f"Data.Conduit.Text.decode: Error decoding stream of {self.args[0]} bytes. Error encountered in stream at offset " f"{self.args[1]}. Encountered at byte sequence {self.args[2]!r}")  # NOQA  #74 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA  #74 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA  #74 (line in Coconut source)

class EncodeException(TextException):  #80 (line in Coconut source)
    """
    EncodeException :: Codec -> Char -> TextException
    """  #83 (line in Coconut source)
    def __str__(self) -> str:  #84 (line in Coconut source)
        return (f"Error encoding {self.args[0].name} when parsing char: {self.args[1]!r}")  #85 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #84 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #84 (line in Coconut source)

class LengthExceeded(TextException):  #89 (line in Coconut source)
    """
    LengthExceeded :: Int -> TextException
    """  #92 (line in Coconut source)
    def __str__(self) -> str:  #93 (line in Coconut source)
        return (f"Data.Conduit.Text.linesBounded: line too long: {self.args[0]}")  #94 (line in Coconut source)


#: utf8 :: Codec

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #93 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #93 (line in Coconut source)

utf8 = Codec(  #99 (line in Coconut source)
    "UTF-8", ((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), lambda bs, end: _codecs.utf_8_decode(bs, "strict", end))  #100 (line in Coconut source)

#: utf16_le :: Codec
utf16_le = Codec(  #104 (line in Coconut source)
    "UTF-16-LE",  #105 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.encode("utf-16-le")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-16-le")),  #106 (line in Coconut source)
    lambda bs, end: _codecs.utf_16_le_decode(bs, "strict", end))  #107 (line in Coconut source)

#: utf16_be :: Codec
utf16_be = Codec(  #111 (line in Coconut source)
    "UTF-16-BE",  #112 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.encode("utf-16-be")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-16-be")),  #113 (line in Coconut source)
    lambda bs, end: _codecs.utf_16_be_decode(bs, "strict", end))  #114 (line in Coconut source)

#: utf32_le :: Codec
utf32_le = Codec(  #118 (line in Coconut source)
    "UTF-32-LE",  #119 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.encode("utf-32-le")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-32-le")),  #120 (line in Coconut source)
    lambda bs, end: _codecs.utf_32_le_decode(bs, "strict", end))  #121 (line in Coconut source)

#: utf32_be :: Codec
utf32_be = Codec(  #125 (line in Coconut source)
    "UTF-32-BE",  #126 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.encode("utf-32-be")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-32-be")),  #127 (line in Coconut source)
    lambda bs, end: _codecs.utf_32_be_decode(bs, "strict", end))  #128 (line in Coconut source)

#: ascii :: Codec
ascii = Codec("ASCII", ((lambda _coconut_obj: _coconut_obj.encode("ascii")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "ascii")), lambda bs, _: _codecs.ascii_decode(bs))  #132 (line in Coconut source)

#: iso8859_1 :: Codec
iso8859_1 = Codec(  #135 (line in Coconut source)
    "ISO-8859-1", ((lambda _coconut_obj: _coconut_obj.encode("latin-1")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "latin-1")), lambda bs, _: _codecs.latin_1_decode(bs))  #136 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _throw(e: Exception) -> _Conduit:  #140 (line in Coconut source)
    return _coconut_tail_call_of(_Action)(throwM(e))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw)  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def encode(codec: Codec) -> Conduit[str, bytes]:  #143 (line in Coconut source)
    """
    encode :: MonadThrow m => Codec -> ConduitT Text ByteString m ()
    -- throws an EncodeException for a character that codec doesn't have
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(_C.awaitForever)(_coconut_partial(_encoded, codec))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _encoded(codec: Codec, text: str) -> _Conduit:  #151 (line in Coconut source)
    _coconut_case_match_to_0 = safe_call(codec.encoder, text)  #152 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #153 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #153 (line in Coconut source)
        _coconut_match_set_name_bs = _coconut_sentinel  #153 (line in Coconut source)
        bs = _coconut_sentinel  #153 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Expected):  #153 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #153 (line in Coconut source)
            _coconut_match_set_name_bs = _coconut_match_temp_0[0]  #153 (line in Coconut source)
            _coconut_case_match_check_0 = True  #153 (line in Coconut source)
    if _coconut_case_match_check_0:  #153 (line in Coconut source)
        bs = _coconut_match_set_name_bs  #153 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
        return _coconut_tail_call_of(_yield_chunk)(bs)  #153 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #154 (line in Coconut source)
            e = _coconut_sentinel  #154 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Expected):  #154 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 0, ('error',))  #154 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #154 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.getattr(_coconut_case_match_to_0, 'error', _coconut_sentinel)  #154 (line in Coconut source)
                if _coconut_match_temp_2 is not _coconut_sentinel:  #154 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_2  #154 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #154 (line in Coconut source)
        if _coconut_case_match_check_0:  #154 (line in Coconut source)
            e = _coconut_match_set_name_e  #154 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
            return _coconut_tail_call_of(_throw)(EncodeException(codec, text[e.start]))  #154 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #152 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Expected, 1)[0] or Expected) or _coconut.isinstance(_coconut_case_match_to_0, Expected):  #152 (line in Coconut source)
                _coconut.match_already_handled()  #152 (line in Coconut source)
            else:  #152 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #152 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #152 (line in Coconut source)

    raise _coconut_MatchError('match safe_call(codec.encoder, text):', _coconut_case_match_to_0)  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #151 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def decode(codec: Codec) -> Conduit[bytes, str]:  #157 (line in Coconut source)
    """
    decode :: MonadThrow m => Codec -> ConduitT ByteString Text m ()
    -- a character can be divided between chunks. Throws a NewDecodeException
    --  for invalid bytes, which it puts back.
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_decoding)(codec, b"", 0)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #157 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _decoding(codec: Codec, rest: bytes, consumed: int) -> _Conduit:  #166 (line in Coconut source)
    """rest is the start of a character, which comes after consumed bytes."""  #167 (line in Coconut source)
    if TYPE_CHECKING:  #169 (line in Coconut source)
        @_coconut_tco  #169 (line in Coconut source)
        def _coconut_where_on_input_0(chunk: Maybe[bytes]) -> _Conduit:  #169 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
            if _coconut.isinstance(chunk, Just):  #171 (line in Coconut source)
                bs = _coconut.fields_of(Just)(chunk)[0]  #171 (line in Coconut source)
                return _decoded(codec, rest + bs, consumed, False)  #171 (line in Coconut source)
            return _decoded(codec, rest, consumed, True)  #172 (line in Coconut source)


    else:  #169 (line in Coconut source)
        @_coconut_tco  #169 (line in Coconut source)
        @_coconut_match_params('1 chunk', {"chunk": 'Maybe[bytes]', "return": '_Conduit'}, closure={"Maybe": lambda: Maybe, "bytes": lambda: bytes, "_Conduit": lambda: _Conduit})  #169 (line in Coconut source)
        def _coconut_where_on_input_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #169 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
            if not _coconut_match_check_0:  #171 (line in Coconut source)
                if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #171 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Just):  #171 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #171 (line in Coconut source)
                            _coconut_match_set_name_bs = _coconut_match_temp_4[0]  #171 (line in Coconut source)
                            if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                _coconut_match_check_0 = True  #171 (line in Coconut source)
                if _coconut_match_check_0:  #171 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #171 (line in Coconut source)

                    return _coconut_tail_call_of(_decoded)(codec, rest + bs, consumed, False)  #171 (line in Coconut source)

            if not _coconut_match_check_0:  #172 (line in Coconut source)
                if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_0 = True  #172 (line in Coconut source)
                if _coconut_match_check_0:  #172 (line in Coconut source)

                    return _coconut_tail_call_of(_decoded)(codec, rest, consumed, True)  #172 (line in Coconut source)



            if _coconut_match_check_0 is False:  #169 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_0)  #168 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoding)  #166 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _decoded(codec: Codec, bs: bytes, consumed: int, at_end: bool) -> _Conduit:  #175 (line in Coconut source)
    result: T.Any = safe_call(codec.decoder, bs, at_end)  #176 (line in Coconut source)
    if not result:  #177 (line in Coconut source)
        n = result.error.start  #178 (line in Coconut source)
        invalid = NewDecodeException(codec.name, consumed + n, bs[n:n + 4])  #179 (line in Coconut source)
        return _coconut_tail_call_of(_then)(  #180 (line in Coconut source)
            _yield_chunk(codec.decoder(bs[:n], True)[0]),  #181 (line in Coconut source)
            lambda: _then(leftover(bs[n:]), lambda: _throw(invalid)))  #182 (line in Coconut source)
    text, size = result.result  #184 (line in Coconut source)
    return _coconut_tail_call_of(_then)(  #185 (line in Coconut source)
        _yield_chunk(text),  #186 (line in Coconut source)
        lambda: _done if at_end else _decoding(codec, bs[size:], consumed + size))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #175 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _detected(start: bytes) -> _Conduit:  #191 (line in Coconut source)
    """Decodes what starts with these bytes, which have been read."""  #192 (line in Coconut source)
    size, codec = (  #193 (line in Coconut source)
        (4, utf32_be) if start == b"\0\0\xfe\xff"  #194 (line in Coconut source)
        else (4, utf32_le) if start == b"\xff\xfe\0\0"  #195 (line in Coconut source)
        else (2, utf16_be) if start.startswith(b"\xfe\xff")  #196 (line in Coconut source)
        else (2, utf16_le) if start.startswith(b"\xff\xfe")  #197 (line in Coconut source)
        else (3, utf8) if start.startswith(b"\xef\xbb\xbf")  #198 (line in Coconut source)
        else (0, utf8))  #199 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_leave(start[size:]), lambda: decode(codec))  #201 (line in Coconut source)


#: detectUtf :: MonadThrow m => ConduitT ByteString Text m ()
#: -- decodes UTF-8, UTF-16, or UTF-32, depending on the byte order mark that
#: --  the input starts with (it's UTF-8 if there isn't one)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected)  #191 (line in Coconut source)


detectUtf: Conduit[bytes, str] = _Under(_B.take(4), _Then(_detected))  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def linesBounded(most: int) -> Conduit[str, str]:  #210 (line in Coconut source)
    """
    linesBounded :: MonadThrow m => Int -> ConduitT Text Text m ()
    -- lines, but throws a LengthExceeded if one is longer than most
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(_bounded)(most, "")  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linesBounded)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _bounded(most: int, start: str) -> _Conduit:  #218 (line in Coconut source)
    if TYPE_CHECKING:  #220 (line in Coconut source)
        @_coconut_tco  #220 (line in Coconut source)
        def _coconut_where_on_input_1(text: Maybe[str]) -> _Conduit:  #220 (line in Coconut source)

            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
            if _coconut.isinstance(text, Just):  #222 (line in Coconut source)
                _coconut_case_text_0 = _coconut.fields_of(Just)(text)[0]  #222 (line in Coconut source)
                return _bounded_lines(most, start, _coconut_case_text_0)  #222 (line in Coconut source)
            return _yield_chunk(start)  #223 (line in Coconut source)


    else:  #220 (line in Coconut source)
        @_coconut_tco  #220 (line in Coconut source)
        @_coconut_match_params('1 text', {"text": 'Maybe[str]', "return": '_Conduit'}, closure={"Maybe": lambda: Maybe, "str": lambda: str, "_Conduit": lambda: _Conduit})  #220 (line in Coconut source)
        def _coconut_where_on_input_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #220 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
            if not _coconut_match_check_1:  #222 (line in Coconut source)
                if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #222 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Just):  #222 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #222 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_6[0]  #222 (line in Coconut source)
                            if not _coconut_match_kwargs:  #222 (line in Coconut source)
                                _coconut_match_check_1 = True  #222 (line in Coconut source)
                if _coconut_match_check_1:  #222 (line in Coconut source)
                    text = _coconut_match_set_name_text  #222 (line in Coconut source)

                    return _coconut_tail_call_of(_bounded_lines)(most, start, text)  #222 (line in Coconut source)

            if not _coconut_match_check_1:  #223 (line in Coconut source)
                if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_1 = True  #223 (line in Coconut source)
                if _coconut_match_check_1:  #223 (line in Coconut source)

                    return _coconut_tail_call_of(_yield_chunk)(start)  #223 (line in Coconut source)



            if _coconut_match_check_1 is False:  #220 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_1)  #219 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounded)  #218 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _bounded_lines(most: int, start: str, text: str) -> _Conduit:  #226 (line in Coconut source)
    n = _run_length((_coconut_complex_partial(_coconut.operator.ne, {1: "\n"}, 2, ())), text)  #227 (line in Coconut source)
    if len(start) + n > most:  #228 (line in Coconut source)
        return _coconut_tail_call_of(_throw)(LengthExceeded(most))  #229 (line in Coconut source)
    if n == len(text):  #230 (line in Coconut source)
        return _coconut_tail_call_of(_bounded)(most, start + text)  #231 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_Yield(start + text[:n]), lambda: _bounded_lines(most, "", text[n + 1:]))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounded_lines)  #226 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _on_line(consumer: Sink[str, T.Any]) -> _Conduit:  #235 (line in Coconut source)
    """consumer on the rest of the line, without the newline or any carriage returns."""  #236 (line in Coconut source)
    return _coconut_tail_call_of(_C.line)(fuse(_C.map(((lambda _coconut_obj: _coconut_obj.replace("\r", "")) if TYPE_CHECKING else _coconut.operator.methodcaller("replace", "\r", ""))), consumer))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_line)  #235 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def foldLines(func: _coconut.typing.Callable[[_coconut_typevar_A_0], Sink[str, _coconut_typevar_A_0]], state: _coconut_typevar_A_0) -> Sink[str, _coconut_typevar_A_0]:  #240 (line in Coconut source)
    """
    foldLines :: Monad m => (a -> ConduitM Text o m a) -> a -> ConduitT Text o m a
    -- runs func(state) on each line, which gives the next state
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(_C.peek, _Then(lambda x: (  #245 (line in Coconut source)
        _Under(_on_line(func(state)), _Then(_coconut_partial(foldLines, func)))  #246 (line in Coconut source)
        if (isinstance)(x, Just)  #247 (line in Coconut source)
        else _Return(state))))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldLines)  #240 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #252 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def withLine(consumer: Sink[str, _coconut_typevar_A_1]) -> Sink[str, Maybe[_coconut_typevar_A_1]]:  #252 (line in Coconut source)
    """
    withLine :: Monad m => ConduitT Text Void m a -> ConduitT Text o m (Maybe a)
    -- runs consumer on the next line, if there is one
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(  #257 (line in Coconut source)
        _C.peek,  #258 (line in Coconut source)
        _Then(  #259 (line in Coconut source)
            lambda x: _on_line(consumer).__fmap__(Just) if (isinstance)(x, Just) else _Return(  #260 (line in Coconut source)
                nothing)))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLine)  #252 (line in Coconut source)


__all__ = [  #267 (line in Coconut source)
    "decodeUtf8",  #268 (line in Coconut source)
    "decodeUtf8Lenient",  #269 (line in Coconut source)
    "encodeUtf8",  #270 (line in Coconut source)
    "take",  #271 (line in Coconut source)
    "drop",  #272 (line in Coconut source)
    "takeWhile",  #273 (line in Coconut source)
    "dropWhile",  #274 (line in Coconut source)
    "lines",  #275 (line in Coconut source)
    "Codec",  #276 (line in Coconut source)
    "TextException",  #277 (line in Coconut source)
    "NewDecodeException",  #278 (line in Coconut source)
    "EncodeException",  #279 (line in Coconut source)
    "LengthExceeded",  #280 (line in Coconut source)
    "utf8",  #281 (line in Coconut source)
    "utf16_le",  #282 (line in Coconut source)
    "utf16_be",  #283 (line in Coconut source)
    "utf32_le",  #284 (line in Coconut source)
    "utf32_be",  #285 (line in Coconut source)
    "ascii",  #286 (line in Coconut source)
    "iso8859_1",  #287 (line in Coconut source)
    "encode",  #288 (line in Coconut source)
    "decode",  #289 (line in Coconut source)
    "detectUtf",  #290 (line in Coconut source)
    "linesBounded",  #291 (line in Coconut source)
    "foldLines",  #292 (line in Coconut source)
    "withLine"]  #293 (line in Coconut source)
