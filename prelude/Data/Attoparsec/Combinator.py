#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6577f572

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Attoparsec/Combinator.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Attoparsec.Combinator: combinators for attoparsec's parsers.

The ones that Haskell names with a prime (which are strict there) end in an
underscore, and do the same as the ones without it. many and some are in
Control.Applicative, but many_ and many1 have more exact types.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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

import prelude.Control.Monad.Combinators as _C  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Parser  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import asParser  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import atEnd  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import endOfInput  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import feed  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import lazy  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import lookAhead  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import satisfyElem  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _coconut_op_U3c_U3f_U3e  # NOQA (re-exported)  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)

def try_(p: Parser[_coconut_typevar_A_0]) -> Parser[_coconut_typevar_A_0]:  #26 (line in Coconut source)
    """
    try :: Parser i a -> Parser i a
    -- does nothing, as a parser always goes back to where it started if it
    --  fails; it's here to make it easy to switch from Parsec
    """  #31 (line in Coconut source)
    return p  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #26 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #35 (line in Coconut source)

@_coconut_tco  #39 (line in Coconut source)
def choice(ps: _coconut.typing.Iterable[Parser[_coconut_typevar_A_1]]) -> Parser[_coconut_typevar_A_1]:  #35 (line in Coconut source)
    """
    choice :: Alternative f => [f a] -> f a
    -- the first of the parsers that succeeds
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(asParser)(_C.choice(ps))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #35 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #43 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def option(x: _coconut_typevar_A_2, p: Parser[_coconut_typevar_B_0]) -> Parser[_coconut.typing.Union[_coconut_typevar_A_2, _coconut_typevar_B_0]]:  #43 (line in Coconut source)
    """
    option :: Alternative f => a -> f a -> f a
    -- p, or x if it fails
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(asParser(p).__alt__)(Parser.__pure__(x))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #43 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def many_(p: Parser[_coconut_typevar_A_3]) -> Parser[T.List[_coconut_typevar_A_3]]:  #51 (line in Coconut source)
    """
    many' :: MonadPlus m => m a -> m [a]
    -- p zero or more times (it must read some input when it succeeds)
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(_C.many)(asParser(p))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many_)  #51 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def many1(p: Parser[_coconut_typevar_A_4]) -> Parser[T.List[_coconut_typevar_A_4]]:  #59 (line in Coconut source)
    """
    many1 :: Alternative f => f a -> f [a]
    -- p one or more times
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(_C.some)(asParser(p))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #59 (line in Coconut source)


many1_ = many1  #67 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def count(n: int, p: Parser[_coconut_typevar_A_5]) -> Parser[T.List[_coconut_typevar_A_5]]:  #70 (line in Coconut source)
    """
    count :: Monad m => Int -> m a -> m [a]
    -- p exactly n times
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(asParser)(_C.count(n, asParser(p)))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #70 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def manyTill(p: Parser[_coconut_typevar_A_6], end: Parser[T.Any]) -> Parser[T.List[_coconut_typevar_A_6]]:  #78 (line in Coconut source)
    """
    manyTill :: Alternative f => f a -> f b -> f [a]
    -- p until end succeeds: string("<!--") *> manyTill(anyChar, string("-->"))
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_C.manyTill)(asParser(p), asParser(end))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #78 (line in Coconut source)


manyTill_ = manyTill  #86 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def sepBy(p: Parser[_coconut_typevar_A_7], sep: Parser[T.Any]) -> Parser[T.List[_coconut_typevar_A_7]]:  #89 (line in Coconut source)
    """
    sepBy :: Alternative f => f a -> f s -> f [a]
    -- p zero or more times, with sep between each two
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_C.sepBy)(asParser(p), asParser(sep))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #89 (line in Coconut source)


sepBy_ = sepBy  #97 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def sepBy1(p: Parser[_coconut_typevar_A_8], sep: Parser[T.Any]) -> Parser[T.List[_coconut_typevar_A_8]]:  #100 (line in Coconut source)
    """
    sepBy1 :: Alternative f => f a -> f s -> f [a]
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(_C.sepBy1)(asParser(p), asParser(sep))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #100 (line in Coconut source)


sepBy1_ = sepBy1  #107 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def skipMany(p: Parser[T.Any]) -> Parser[Unit]:  #110 (line in Coconut source)
    """
    skipMany :: Alternative f => f a -> f ()
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(_C.skipMany)(asParser(p))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def skipMany1(p: Parser[T.Any]) -> Parser[Unit]:  #117 (line in Coconut source)
    """
    skipMany1 :: Alternative f => f a -> f ()
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(_C.skipSome)(asParser(p))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #117 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def eitherP(p: Parser[_coconut_typevar_A_9], q: Parser[_coconut_typevar_B_1]) -> Parser[Either[_coconut_typevar_A_9, _coconut_typevar_B_1]]:  #124 (line in Coconut source)
    """
    eitherP :: Alternative f => f a -> f b -> f (Either a b)
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_C.eitherP)(asParser(p), asParser(q))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherP)  #124 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U3f_U3e",  #131 (line in Coconut source)
    "Parser",  #133 (line in Coconut source)
    "atEnd",  #134 (line in Coconut source)
    "endOfInput",  #135 (line in Coconut source)
    "feed",  #136 (line in Coconut source)
    "lookAhead",  #137 (line in Coconut source)
    "lazy",  #138 (line in Coconut source)
    "satisfyElem",  #139 (line in Coconut source)
    "try_",  #140 (line in Coconut source)
    "choice",  #141 (line in Coconut source)
    "option",  #142 (line in Coconut source)
    "many_",  #143 (line in Coconut source)
    "many1",  #144 (line in Coconut source)
    "many1_",  #145 (line in Coconut source)
    "count",  #146 (line in Coconut source)
    "manyTill",  #147 (line in Coconut source)
    "manyTill_",  #148 (line in Coconut source)
    "sepBy",  #149 (line in Coconut source)
    "sepBy_",  #150 (line in Coconut source)
    "sepBy1",  #151 (line in Coconut source)
    "sepBy1_",  #152 (line in Coconut source)
    "skipMany",  #153 (line in Coconut source)
    "skipMany1",  #154 (line in Coconut source)
    "eitherP"]  #155 (line in Coconut source)
