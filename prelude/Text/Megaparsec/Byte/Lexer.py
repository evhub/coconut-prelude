#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf459e5b0

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Text/Megaparsec/Byte/Lexer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Megaparsec.Byte.Lexer: Text.Megaparsec.Char.Lexer for bytes (without
the parts for indentation, which also work on bytes if they're only given
parsers of bytes). Import it with a name:

    import prelude.Text.Megaparsec.Byte.Lexer as L
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
from builtins import float as _Float  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Data.Char import isDigit  #13 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #13 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #13 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #14 (line in Coconut source)
from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #16 (line in Coconut source)
from prelude.Text.Megaparsec import anySingle  #16 (line in Coconut source)
from prelude.Text.Megaparsec import chunk  #16 (line in Coconut source)
from prelude.Text.Megaparsec import label  #16 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #16 (line in Coconut source)
from prelude.Text.Megaparsec import manyTill  #16 (line in Coconut source)
from prelude.Text.Megaparsec import option  #16 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhileP  #16 (line in Coconut source)
from prelude.Text.Megaparsec import _made_of  #16 (line in Coconut source)
from prelude.Text.Megaparsec import _parser  #16 (line in Coconut source)
from prelude.Text.Megaparsec.Byte import char  #28 (line in Coconut source)
from prelude.Text.Megaparsec.Byte import char_  #28 (line in Coconut source)
from prelude.Text.Megaparsec.Byte import string_  #28 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import space  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import lexeme  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import symbol  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import _digits  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import _integer  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import _numbers  # NOQA (re-exported)  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def symbol_(spaces: Parsec[T.Any], s: bytes) -> Parsec[bytes]:  #32 (line in Coconut source)
    """
    symbol' :: MonadParsec e s m => m () -> ByteString -> m ByteString
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(lexeme)(spaces, string_(s))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol_)  #32 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def skipLineComment(prefix: bytes) -> Parsec[Unit]:  #39 (line in Coconut source)
    """
    skipLineComment :: MonadParsec e s m => ByteString -> m ()
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(_made_of)((),  #43 (line in Coconut source)
        chunk(prefix).__bind__(  #45 (line in Coconut source)
            lambda _: takeWhileP(Just("character"), (_coconut_complex_partial(_coconut.operator.ne, {1: 10}, 2, ()))).__fmap__(const(()))))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipLineComment)  #39 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def skipBlockComment(start: bytes, end: bytes) -> Parsec[Unit]:  #51 (line in Coconut source)
    """
    skipBlockComment :: MonadParsec e s m => ByteString -> ByteString -> m ()
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(_made_of)((),  #55 (line in Coconut source)
        chunk(start).__bind__(lambda _: manyTill(anySingle, chunk(end)).__fmap__(const(()))))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipBlockComment)  #51 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def skipBlockCommentNested(start: bytes, end: bytes) -> Parsec[Unit]:  #61 (line in Coconut source)
    """
    skipBlockCommentNested :: MonadParsec e s m => ByteString -> ByteString -> m ()
    """  #64 (line in Coconut source)
    _coconut_where_inside_0 = lazy(lambda: skipBlockCommentNested(start, end)).__alt__(anySingle)  #68 (line in Coconut source)


    return _coconut_tail_call_of(_made_of)(  #65 (line in Coconut source)
        (), chunk(start).__bind__(lambda _: manyTill(_coconut_where_inside_0, chunk(end)).__fmap__(const(()))))  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipBlockCommentNested)  #61 (line in Coconut source)


_decimal: Parsec[str] = _digits(Just("digit"), _coconut_base_compose(chr, (isDigit, 0, False)))  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

#: decimal :: (MonadParsec e s m, Num a) => m a
#: -- an integer, without a sign or prefix (as in all of these)
decimal: Parsec[int] = label("integer", _decimal.__fmap__(int))  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
binary: Parsec[int] = _integer(2, "binary integer", ((lambda _: _ in b"01") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in b"01")))  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
octal: Parsec[int] = _integer(8, "octal integer", _coconut_base_compose(chr, (isOctDigit, 0, False)))  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
hexadecimal: Parsec[int] = _integer(16, "hexadecimal integer", _coconut_base_compose(chr, (isHexDigit, 0, False)))  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

_scientific, _float = _numbers(  #80 (line in Coconut source)
    char(46), char_(101), char(43).__alt__(char(45)).__fmap__(chr), _decimal)  #81 (line in Coconut source)

#: scientific :: MonadParsec e s m => m Scientific
#: -- a number, with or without a decimal point and an exponent
scientific: Parsec[Scientific] = _scientific  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)

#: float :: (MonadParsec e s m, RealFloat a) => m a
#: -- a number that has a decimal point, an exponent, or both
float: Parsec[_Float] = _float  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    _coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #93 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #93 (line in Coconut source)
    @_coconut.typing.overload  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def signed(spaces: Parsec[T.Any], p: Parsec[_coconut_typevar_N_0]) -> Parsec[_coconut_typevar_N_0]:  #93 (line in Coconut source)
        """
    signed :: (MonadParsec e s m, Num a) => m () -> m a -> m a
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
    @_coconut.typing.overload  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def signed(spaces: T.Any, p: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #93 (line in Coconut source)
        """
    signed :: (MonadParsec e s m, Num a) => m () -> m a -> m a
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def signed(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    signed :: (MonadParsec e s m, Num a) => m () -> m a -> m a
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('0 spaces, p')  #93 (line in Coconut source)
    def signed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    signed :: (MonadParsec e s m, Num a) => m () -> m a -> m a
    """  #93 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("spaces" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spaces")  #99 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #99 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_match_temp_0  #99 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_1  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                spaces = _coconut_match_set_name_spaces  #99 (line in Coconut source)
                p = _coconut_match_set_name_p  #99 (line in Coconut source)

                _coconut_where_sign_0 = char(43).__fmap__(const(ident)).__alt__(char(45).__fmap__(const((_coconut_minus))))  #103 (line in Coconut source)


                return _coconut_tail_call_of(_made_of)((spaces, p),  #99 (line in Coconut source)
                    (bind)(option(ident, lexeme(spaces, _coconut_where_sign_0)), (lambda f: (fmap)(f, _parser(p)))))  #101 (line in Coconut source)


        if _coconut_match_check_0 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def signed[N, M]', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




__all__ = [  #106 (line in Coconut source)
    "space",  #107 (line in Coconut source)
    "lexeme",  #108 (line in Coconut source)
    "symbol",  #109 (line in Coconut source)
    "symbol_",  #110 (line in Coconut source)
    "skipLineComment",  #111 (line in Coconut source)
    "skipBlockComment",  #112 (line in Coconut source)
    "skipBlockCommentNested",  #113 (line in Coconut source)
    "decimal",  #114 (line in Coconut source)
    "binary",  #115 (line in Coconut source)
    "octal",  #116 (line in Coconut source)
    "hexadecimal",  #117 (line in Coconut source)
    "scientific",  #118 (line in Coconut source)
    "float",  #119 (line in Coconut source)
    "signed"]  #120 (line in Coconut source)
