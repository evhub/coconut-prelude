#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x460497a7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Pipes/Text/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Text (the pipes-text package): text that comes in pieces, as producers of
strs. What's done with it doesn't depend on where the pieces end:

    import prelude.Pipes.Text as Text

    over(Text.lines, takes_$(2), Text.stdin)  # the first two lines

    runSafeT(Text.length(Text.readFile("notes.txt")))

Nothing ever needs a whole line to be in memory: a group, as of lines or words,
is a producer as well (see Pipes.Group). splitAt, span, break_, word, and line
are lenses to the beginning, for view and Pipes.Parse's zoom.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.Control.Lens.Lens import Lens  #20 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import FreeT  #21 (line in Coconut source)
import prelude.Data.Text as _T  #22 (line in Coconut source)
from prelude.Pipes import Pipe  #23 (line in Coconut source)
from prelude.Pipes import Producer  #23 (line in Coconut source)
from prelude.Pipes import await_  #23 (line in Coconut source)
from prelude.Pipes import cat  #23 (line in Coconut source)
from prelude.Pipes import yield_  #23 (line in Coconut source)
from prelude.Pipes.Group import concats  #24 (line in Coconut source)
from prelude.Pipes.Group import intercalates  #24 (line in Coconut source)
from prelude.Pipes.Parse import Parser  #25 (line in Coconut source)
import prelude.Pipes.Prelude as P  #26 (line in Coconut source)
from prelude.base.chunks import break_  #27 (line in Coconut source)
from prelude.base.chunks import breakOn  #27 (line in Coconut source)
from prelude.base.chunks import chunksOf  #27 (line in Coconut source)
from prelude.base.chunks import chunksOf_  #27 (line in Coconut source)
from prelude.base.chunks import concatMap  #27 (line in Coconut source)
from prelude.base.chunks import drop  #27 (line in Coconut source)
from prelude.base.chunks import dropWhile  #27 (line in Coconut source)
from prelude.base.chunks import find  #27 (line in Coconut source)
from prelude.base.chunks import group  #27 (line in Coconut source)
from prelude.base.chunks import groupBy  #27 (line in Coconut source)
from prelude.base.chunks import groups  #27 (line in Coconut source)
from prelude.base.chunks import groupsBy  #27 (line in Coconut source)
from prelude.base.chunks import head  #27 (line in Coconut source)
from prelude.base.chunks import index  #27 (line in Coconut source)
from prelude.base.chunks import intersperse  #27 (line in Coconut source)
from prelude.base.chunks import last  #27 (line in Coconut source)
from prelude.base.chunks import length  #27 (line in Coconut source)
from prelude.base.chunks import line  #27 (line in Coconut source)
from prelude.base.chunks import maximum  #27 (line in Coconut source)
from prelude.base.chunks import minimum  #27 (line in Coconut source)
from prelude.base.chunks import null  #27 (line in Coconut source)
from prelude.base.chunks import pack  #27 (line in Coconut source)
from prelude.base.chunks import span  #27 (line in Coconut source)
from prelude.base.chunks import splitAt  #27 (line in Coconut source)
from prelude.base.chunks import splitOn  #27 (line in Coconut source)
from prelude.base.chunks import splits  #27 (line in Coconut source)
from prelude.base.chunks import splitsWith  #27 (line in Coconut source)
from prelude.base.chunks import take  #27 (line in Coconut source)
from prelude.base.chunks import takeWhile  #27 (line in Coconut source)
from prelude.base.chunks import unpack  #27 (line in Coconut source)
from prelude.base.chunks import word  #27 (line in Coconut source)
from prelude.base.chunks import map  #27 (line in Coconut source)
from prelude.base.chunks import filter  #27 (line in Coconut source)
from prelude.base.chunks import any  #27 (line in Coconut source)
from prelude.base.chunks import all  #27 (line in Coconut source)
from prelude.base.chunks import scan  #27 (line in Coconut source)
from prelude.base.chunks import lines_and_unlines  #27 (line in Coconut source)
from prelude.base.chunks import words as _words  #27 (line in Coconut source)
from prelude.base.chunks import fold_elems as foldChars  #27 (line in Coconut source)
from prelude.base.chunks import next_elem as nextChar  #27 (line in Coconut source)
from prelude.base.chunks import draw_elem as drawChar  #27 (line in Coconut source)
from prelude.base.chunks import undraw_elem as unDrawChar  #27 (line in Coconut source)
from prelude.base.chunks import peek_elem as peekChar  #27 (line in Coconut source)
from prelude.base.chunks import is_end_of_elems as isEndOfChars  #27 (line in Coconut source)


# Producers:


@_coconut_tco  #78 (line in Coconut source)
def fromLazy(text: str) -> Producer[str, Unit]:  #78 (line in Coconut source)
    """
    fromLazy :: Monad m => TL.Text -> Producer' Text m ()
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(yield_)(text)  #82 (line in Coconut source)


# Pipes:


#: toCaseFold :: Monad m => Pipe Text Text m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLazy)  #78 (line in Coconut source)


toCaseFold: Pipe[str, str, T.Never] = P.map(_T.toCaseFold)  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)

#: toLower :: Monad m => Pipe Text Text m r
toLower: Pipe[str, str, T.Never] = P.map(_T.toLower)  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)

#: toUpper :: Monad m => Pipe Text Text m r
toUpper: Pipe[str, str, T.Never] = P.map(_T.toUpper)  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _strip_start(text: str) -> Pipe[str, str, T.Never]:  #98 (line in Coconut source)
    if text:  #99 (line in Coconut source)
        return _coconut_tail_call_of((bind))(T.cast(T.Any, yield_(text)), (lambda _: cat))  #99 (line in Coconut source)
    return stripStart  #99 (line in Coconut source)


#: stripStart :: Monad m => Pipe Text Text m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strip_start)  #98 (line in Coconut source)


stripStart: Pipe[str, str, T.Never] = (bind)(await_,  #103 (line in Coconut source)
    (lambda text: _strip_start(_T.stripStart(text))))  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


# Folds:


def toLazy(p: Producer[str, T.Any]) -> str:  #111 (line in Coconut source)
    """
    toLazy :: Producer Text Identity () -> TL.Text
    """  #114 (line in Coconut source)
    return "".join(P.toList(p))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLazy)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def toLazyM(p: Producer[str, T.Any]) -> T.Any:  #118 (line in Coconut source)
    """
    toLazyM :: Monad m => Producer Text m () -> m TL.Text
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(fmap)("".join, P.toListM(p))  #122 (line in Coconut source)


# Lines and words:


#: lines :: Monad m => Lens' (Producer Text m r) (FreeT (Producer Text m) m r)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLazyM)  #118 (line in Coconut source)


lines: Lens  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)
#: unlines :: Monad m => Lens' (FreeT (Producer Text m) m r) (Producer Text m r)
unlines: Lens  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)
lines, unlines = lines_and_unlines("\n")  #132 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _unwords(found: FreeT) -> Producer[str, T.Any]:  #135 (line in Coconut source)
    return _coconut_tail_call_of(intercalates)(yield_(" "), found)  #135 (line in Coconut source)


#: words :: Monad m => Lens' (Producer Text m r) (FreeT (Producer Text m) m r)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwords)  #135 (line in Coconut source)


words: Lens = lens(_words, lambda _, found: _unwords(found))  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)

#: unwords :: Monad m => Lens' (FreeT (Producer Text m) m r) (Producer Text m r)
unwords: Lens = lens(_unwords, lambda _, p: _words(p))  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)

#: intercalate :: Monad m => Producer Text m () -> FreeT (Producer Text m) m r -> Producer Text m r
intercalate = intercalates  #145 (line in Coconut source)


__all__ = [  #148 (line in Coconut source)
    "take",  #149 (line in Coconut source)
    "takeWhile",  #150 (line in Coconut source)
    "head",  #151 (line in Coconut source)
    "last",  #152 (line in Coconut source)
    "null",  #153 (line in Coconut source)
    "length",  #154 (line in Coconut source)
    "maximum",  #155 (line in Coconut source)
    "minimum",  #156 (line in Coconut source)
    "find",  #157 (line in Coconut source)
    "index",  #158 (line in Coconut source)
    "splitAt",  #159 (line in Coconut source)
    "span",  #160 (line in Coconut source)
    "break_",  #161 (line in Coconut source)
    "breakOn",  #162 (line in Coconut source)
    "groupBy",  #163 (line in Coconut source)
    "group",  #164 (line in Coconut source)
    "word",  #165 (line in Coconut source)
    "line",  #166 (line in Coconut source)
    "drop",  #167 (line in Coconut source)
    "dropWhile",  #168 (line in Coconut source)
    "intersperse",  #169 (line in Coconut source)
    "pack",  #170 (line in Coconut source)
    "unpack",  #171 (line in Coconut source)
    "chunksOf",  #172 (line in Coconut source)
    "chunksOf_",  #173 (line in Coconut source)
    "splitsWith",  #174 (line in Coconut source)
    "splits",  #175 (line in Coconut source)
    "splitOn",  #176 (line in Coconut source)
    "groupsBy",  #177 (line in Coconut source)
    "groups",  #178 (line in Coconut source)
    "concatMap",  #179 (line in Coconut source)
    "map",  #180 (line in Coconut source)
    "filter",  #181 (line in Coconut source)
    "any",  #182 (line in Coconut source)
    "all",  #183 (line in Coconut source)
    "scan",  #184 (line in Coconut source)
    "fromLazy",  #185 (line in Coconut source)
    "toCaseFold",  #186 (line in Coconut source)
    "toLower",  #187 (line in Coconut source)
    "toUpper",  #188 (line in Coconut source)
    "stripStart",  #189 (line in Coconut source)
    "toLazy",  #190 (line in Coconut source)
    "toLazyM",  #191 (line in Coconut source)
    "foldChars",  #192 (line in Coconut source)
    "nextChar",  #193 (line in Coconut source)
    "drawChar",  #194 (line in Coconut source)
    "unDrawChar",  #195 (line in Coconut source)
    "peekChar",  #196 (line in Coconut source)
    "isEndOfChars",  #197 (line in Coconut source)
    "lines",  #198 (line in Coconut source)
    "unlines",  #199 (line in Coconut source)
    "words",  #200 (line in Coconut source)
    "unwords",  #201 (line in Coconut source)
    "intercalate",  #202 (line in Coconut source)
    "intercalates",  #203 (line in Coconut source)
    "concats",  #204 (line in Coconut source)
    "FreeT",  #205 (line in Coconut source)
    "Parser"]  #206 (line in Coconut source)
