#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xea42a0f5

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/base/chunks.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What Pipes.ByteString and Pipes.Text share: producers of chunks, strs or bytes,
as if they were producers of what's in them (characters, or ints). Where the
chunks end doesn't matter, and empty ones are left out.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
import builtins as _builtins  #8 (line in Coconut source)

from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import liftIO  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import catchJust  #12 (line in Coconut source)
from prelude.Control.Lens import view  #13 (line in Coconut source)
from prelude.Control.Lens.Lens import Lens  #14 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import Free  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import FreeT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import Pure  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import runFreeT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #16 (line in Coconut source)
from prelude.Data.Char import isSpace as _is_space_char  #17 (line in Coconut source)
from prelude.Pipes import Consumer  #18 (line in Coconut source)
from prelude.Pipes import Pipe  #18 (line in Coconut source)
from prelude.Pipes import Producer  #18 (line in Coconut source)
from prelude.Pipes import await_  #18 (line in Coconut source)
from prelude.Pipes import each  #18 (line in Coconut source)
from prelude.Pipes import for_  #18 (line in Coconut source)
from prelude.Pipes import next  #18 (line in Coconut source)
from prelude.Pipes import yield_  #18 (line in Coconut source)
from prelude.Pipes import _Action  #18 (line in Coconut source)
from prelude.Pipes import _Return  #18 (line in Coconut source)
from prelude.Pipes import _next  #18 (line in Coconut source)
from prelude.Pipes.Group import concats  #21 (line in Coconut source)
from prelude.Pipes.Group import folds  #21 (line in Coconut source)
from prelude.Pipes.Group import intercalates  #21 (line in Coconut source)
from prelude.Pipes.Group import maps  #21 (line in Coconut source)
from prelude.Pipes.Group import chunksOf as _chunks_of  #21 (line in Coconut source)
from prelude.Pipes.Group import _drained  #21 (line in Coconut source)
from prelude.Pipes.Parse import Parser  #29 (line in Coconut source)
from prelude.Pipes.Parse import splitting  #29 (line in Coconut source)
import prelude.Pipes.Prelude as _P  #30 (line in Coconut source)
from prelude.System.IO.Error import isResourceVanishedError  #31 (line in Coconut source)


#: Coconut's own (this module has another)
_scan_list = scan  #35 (line in Coconut source)

#: a chunk, and what's in it
if TYPE_CHECKING:  #38 (line in Coconut source)
    Chunk = _coconut.TypeAliasType("Chunk", '_coconut.typing.Union[str, bytes]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    Chunk = _coconut_type_alias('Chunk', '_coconut.typing.Union[str, bytes]', _coconut.globals())  #38 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    Elem = _coconut.TypeAliasType("Elem", 'T.Any')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    Elem = _coconut_type_alias('Elem', 'T.Any', _coconut.globals())  #39 (line in Coconut source)



# Chunks:


def singleton(x: Elem) -> T.Any:  #45 (line in Coconut source)
    """A chunk with just x."""  #46 (line in Coconut source)
    return bytes([x,]) if (_coconut.isinstance)(x, int) else x  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #45 (line in Coconut source)


def _like(chunk: T.Any, xs: _coconut.typing.Iterable[Elem]) -> T.Any:  #50 (line in Coconut source)
    """A chunk of the same kind as chunk."""  #51 (line in Coconut source)
    return "".join(xs) if (_coconut.isinstance)(chunk, str) else bytes(xs)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #50 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _length_of(pred: _coconut.typing.Callable[[Elem], T.Any], xs: T.Any) -> int:  #55 (line in Coconut source)
    """How many of the first elements pred is true of."""  #56 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.next)((i for i, x in enumerate(xs) if not pred(x)), len(xs))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_length_of)  #55 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _some(xs: T.Any) -> Producer[T.Any, Unit]:  #60 (line in Coconut source)
    if xs:  #60 (line in Coconut source)
        return _coconut_tail_call_of(yield_)(xs)  #60 (line in Coconut source)
    return _coconut_tail_call_of(_Return)(())  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #60 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def is_space(x: Elem) -> bool:  #63 (line in Coconut source)
    if (_coconut.isinstance)(x, int):  #64 (line in Coconut source)
        return _coconut_tail_call_of(_is_space_char)(chr(x))  #64 (line in Coconut source)
    return _coconut_tail_call_of(_is_space_char)(x)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_space)  #63 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _next_some(p: Producer[T.Any, T.Any]) -> T.Any:  #67 (line in Coconut source)
    """The next chunk that isn't empty, and the rest, or the result."""  #68 (line in Coconut source)
    return _coconut_tail_call_of((bind))(next(p), (lambda found: (  #69 (line in Coconut source)
        _next_some(found.x[1]) if (isinstance)(found, Right) and not found.x[0]  #70 (line in Coconut source)
        else pure(found))))  #71 (line in Coconut source)


# Pipes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_some)  #67 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def map(func: _coconut.typing.Callable[[Elem], Elem]) -> Pipe[T.Any, T.Any, T.Never]:  #78 (line in Coconut source)
    """
    map :: Monad m => (Char -> Char) -> Pipe Text Text m r
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(_P.map)(lambda xs: _like(xs, _builtins.map(func, xs)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def concatMap(func: _coconut.typing.Callable[[Elem], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #85 (line in Coconut source)
    """
    concatMap :: Monad m => (Char -> Text) -> Pipe Text Text m r
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(_P.map)(lambda xs: xs[:0].join(_builtins.map(func, xs)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[Elem], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #92 (line in Coconut source)
    """
    filter :: Monad m => (Char -> Bool) -> Pipe Text Text m r
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_P.map)(lambda xs: _like(xs, _builtins.filter(pred, xs)))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def take(n: int) -> Pipe[T.Any, T.Any, Unit]:  #99 (line in Coconut source)
    """
    take :: (Monad m, Integral a) => a -> Pipe Text Text m ()
    """  #102 (line in Coconut source)
    if n <= 0:  #103 (line in Coconut source)
        return _coconut_tail_call_of(_Return)(())  #103 (line in Coconut source)
    return _coconut_tail_call_of((bind))(await_,  #103 (line in Coconut source)
        (lambda xs: (bind)(yield_(xs[:n]), (lambda _: take(n - len(xs))))))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #99 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[Elem], T.Any]) -> Pipe[T.Any, T.Any, Unit]:  #108 (line in Coconut source)
    """
    takeWhile :: Monad m => (Char -> Bool) -> Pipe Text Text m ()
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of((bind))(await_, _coconut_partial(_take_while, pred))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _take_while(pred: _coconut.typing.Callable[[Elem], T.Any], xs: T.Any) -> Pipe[T.Any, T.Any, Unit]:  #115 (line in Coconut source)
    _coconut_where_n_0 = _length_of(pred, xs)  #117 (line in Coconut source)


    return _coconut_tail_call_of((bind))(yield_(xs[:_coconut_where_n_0]), (lambda _: takeWhile(pred) if _coconut_where_n_0 == len(xs) else _Return(())))  #116 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_while)  #115 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def scan(func: _coconut.typing.Callable[[Elem, Elem], Elem], begin: Elem) -> Pipe[T.Any, T.Any, T.Never]:  #120 (line in Coconut source)
    """
    scan :: Monad m => (Char -> Char -> Char) -> Char -> Pipe Text Text m r
    -- what func makes of everything so far, starting with begin
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of((bind))(yield_(singleton(begin)), (lambda _: _scan(func, begin)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _scan(func: _coconut.typing.Callable[[Elem, Elem], Elem], last_one: Elem) -> Pipe[T.Any, T.Any, T.Never]:  #128 (line in Coconut source)
    return _coconut_tail_call_of((bind))(await_, _coconut_partial(_scan_chunk, func, last_one))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scan)  #128 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _scan_chunk(  #132 (line in Coconut source)
    func: _coconut.typing.Callable[[Elem, Elem], Elem],  #133 (line in Coconut source)
    last_one: Elem,  #134 (line in Coconut source)
    xs: T.Any  #135 (line in Coconut source)
    ) -> Pipe[T.Any, T.Any, T.Never]:  #136 (line in Coconut source)
    _coconut_where_scanned_0 = list(_scan_list(func, xs, last_one))  #138 (line in Coconut source)


    # Folds:


    return _coconut_tail_call_of((bind))(yield_(_like(xs, _coconut_where_scanned_0[1:])), (lambda _: _scan(func, _coconut_where_scanned_0[-1])))  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scan_chunk)  #132 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def fold_elems(  #144 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, Elem], T.Any],  #145 (line in Coconut source)
    begin: T.Any,  #146 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #147 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #148 (line in Coconut source)
    ) -> T.Any:  #149 (line in Coconut source)
    """
    foldChars :: Monad m => (x -> Char -> x) -> x -> (x -> r) -> Producer Text m () -> m r
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_P.fold)(lambda acc, xs: reduce(func, xs, acc), begin, done, p)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_elems)  #144 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def head(p: Producer[T.Any, T.Any]) -> T.Any:  #156 (line in Coconut source)
    """
    head :: Monad m => Producer Text m () -> m (Maybe Char)
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #160 (line in Coconut source)
        lambda found: Just(found.x[0][0]) if (isinstance)(found, Right) else nothing,  #161 (line in Coconut source)
        _next_some(p))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #156 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def last(p: Producer[T.Any, T.Any]) -> T.Any:  #166 (line in Coconut source)
    """
    last :: Monad m => Producer Text m () -> m (Maybe Char)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_P.fold)(lambda found, xs: Just(xs[-1]) if xs else found, nothing, ident, p)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def null(p: Producer[T.Any, T.Any]) -> T.Any:  #173 (line in Coconut source)
    """
    null :: Monad m => Producer Text m () -> m Bool
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(fmap)((_coconut_complex_partial(isinstance, {1: Left}, 2, ())), _next_some(p))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def length(p: Producer[T.Any, T.Any]) -> T.Any:  #180 (line in Coconut source)
    """
    length :: (Monad m, Num n) => Producer Text m () -> m n
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(_P.fold)(lambda n, xs: n + len(xs), 0, ident, p)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[Elem], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #187 (line in Coconut source)
    """
    any :: Monad m => (Char -> Bool) -> Producer Text m () -> m Bool
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_P.any)(lambda xs: _builtins.any(_builtins.map(pred, xs)), p)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[Elem], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #194 (line in Coconut source)
    """
    all :: Monad m => (Char -> Bool) -> Producer Text m () -> m Bool
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_P.all)(lambda xs: _builtins.all(_builtins.map(pred, xs)), p)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _of_all(  #201 (line in Coconut source)
    choose: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any],  #202 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #203 (line in Coconut source)
    ) -> T.Any:  #204 (line in Coconut source)
    return _coconut_tail_call_of(_P.fold)(  #205 (line in Coconut source)
        lambda found, xs: Just(choose([*found, *xs])) if xs else found, nothing, ident, p)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_all)  #201 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def maximum(p: Producer[T.Any, T.Any]) -> T.Any:  #210 (line in Coconut source)
    """
    maximum :: Monad m => Producer Text m () -> m (Maybe Char)
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(_of_all)(max, p)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #210 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def minimum(p: Producer[T.Any, T.Any]) -> T.Any:  #217 (line in Coconut source)
    """
    minimum :: Monad m => Producer Text m () -> m (Maybe Char)
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(_of_all)(min, p)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def elem(x: Elem, p: Producer[T.Any, T.Any]) -> T.Any:  #224 (line in Coconut source)
    """
    elem :: Monad m => Word8 -> Producer ByteString m () -> m Bool
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(_P.any)((_coconut_partial(_coconut_in, x)), p)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def notElem(x: Elem, p: Producer[T.Any, T.Any]) -> T.Any:  #231 (line in Coconut source)
    """
    notElem :: Monad m => Word8 -> Producer ByteString m () -> m Bool
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(fmap)((_coconut.operator.not_), elem(x, p))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[Elem], T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #238 (line in Coconut source)
    """
    find :: Monad m => (Char -> Bool) -> Producer Text m () -> m (Maybe Char)
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(head)(dropWhile(lambda x: not pred(x), p))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def index(n: int, p: Producer[T.Any, T.Any]) -> T.Any:  #245 (line in Coconut source)
    """
    index :: (Monad m, Integral a) => a -> Producer Text m () -> m (Maybe Char)
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(head)(drop(n, p))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def count(x: Elem, p: Producer[T.Any, T.Any]) -> T.Any:  #252 (line in Coconut source)
    """
    count :: (Monad m, Num n) => Word8 -> Producer ByteString m () -> m n
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_P.fold)(lambda n, xs: n + xs.count(x), 0, ident, p)  #256 (line in Coconut source)


# Parsing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #252 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def next_elem(p: Producer[T.Any, T.Any]) -> T.Any:  #262 (line in Coconut source)
    """
    nextChar :: Monad m => Producer Text m r -> m (Either r (Char, Producer Text m r))
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_split_first, _next_some(p))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_elem)  #262 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    def _split_first(found: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]) -> Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]:  #269 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #271 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #271 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #271 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #271 (line in Coconut source)
            xs = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #271 (line in Coconut source)
            rest = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #271 (line in Coconut source)
            return Right((xs[0], (seqM)(_some(xs[1:]), rest)))  #271 (line in Coconut source)
        ended = found  #272 (line in Coconut source)
        return ended  #272 (line in Coconut source)


else:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]', "return": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]'})  #269 (line in Coconut source)
    def _split_first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        if not _coconut_match_check_0:  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #271 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #271 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #271 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #271 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_2[0]  #271 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_2[1]  #271 (line in Coconut source)
                            if not _coconut_match_kwargs:  #271 (line in Coconut source)
                                _coconut_match_check_0 = True  #271 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #271 (line in Coconut source)
                        _coconut_match_check_0 = None  #271 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #271 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #271 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #271 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((xs, rest)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #271 (line in Coconut source)

                return _coconut_tail_call_of(Right)((xs[0], (seqM)(_some(xs[1:]), rest)))  #271 (line in Coconut source)

        if not _coconut_match_check_0:  #272 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ended" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ended")  #272 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut_match_temp_3  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                    _coconut_match_check_0 = True  #272 (line in Coconut source)
            if _coconut_match_check_0:  #272 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #272 (line in Coconut source)

                return ended  #272 (line in Coconut source)



        if not _coconut_match_check_0:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _split_first', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #269 (line in Coconut source)




if TYPE_CHECKING:  #275 (line in Coconut source)
    def _drawn(found: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]) -> (_coconut.typing.Tuple[Maybe[T.Any], T.Any]):  #275 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #275 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #275 (line in Coconut source)
                pass  #275 (line in Coconut source)
            elif _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #275 (line in Coconut source)
                _coconut.match_unhandled(found)  #275 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #275 (line in Coconut source)
                    pass  #275 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #275 (line in Coconut source)
            else:  #275 (line in Coconut source)
                _coconut.match_must_be_total(found)  #275 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        if _coconut.isinstance(found, Left):  #277 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Left)(found))[0]  #277 (line in Coconut source)
            return (nothing, _Return(r))  #277 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #278 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #278 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #278 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #278 (line in Coconut source)
            x = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #278 (line in Coconut source)
            rest = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #278 (line in Coconut source)
            return (Just(x), rest)  #278 (line in Coconut source)


        #: drawChar :: Monad m => Parser Text m (Maybe Char)
        raise _coconut.NotImplementedError  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]', "return": '(_coconut.typing.Tuple[Maybe[T.Any], T.Any])'})  #275 (line in Coconut source)
    def _drawn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #275 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        if not _coconut_match_check_1:  #277 (line in Coconut source)
            if _coconut_match_args_len == 1:  #277 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #277 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #277 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_5[0]  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_1 = True  #277 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #277 (line in Coconut source)
                        _coconut_match_check_1 = None  #277 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #277 (line in Coconut source)
            if _coconut_match_check_1:  #277 (line in Coconut source)
                r = _coconut_match_set_name_r  #277 (line in Coconut source)

                return (nothing, _Return(r))  #277 (line in Coconut source)

        if not _coconut_match_check_1:  #278 (line in Coconut source)
            if _coconut_match_args_len == 1:  #278 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #278 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #278 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #278 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #278 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #278 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_8[1]  #278 (line in Coconut source)
                            if not _coconut_match_kwargs:  #278 (line in Coconut source)
                                _coconut_match_check_1 = True  #278 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #278 (line in Coconut source)
                        _coconut_match_check_1 = None  #278 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)
                x = _coconut_match_set_name_x  #278 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #278 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #278 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((x, rest)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #278 (line in Coconut source)

                return (Just(x), rest)  #278 (line in Coconut source)




        if not _coconut_match_check_1:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drawn', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #275 (line in Coconut source)




draw_elem: Parser[T.Any, Maybe[T.Any]] = StateT(_coconut_base_compose(next_elem, (_coconut_partial(fmap, _drawn), 0, False)))  #282 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #282 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def undraw_elem(x: Elem) -> Parser[T.Any, Unit]:  #285 (line in Coconut source)
    """
    unDrawChar :: Monad m => Char -> Parser Text m ()
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda rest: (seqM)(yield_(singleton(x)), rest))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(undraw_elem)  #285 (line in Coconut source)


if TYPE_CHECKING:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def _put_back(found: Maybe[T.Any]) -> Parser[T.Any, Maybe[T.Any]]:  #292 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #294 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #294 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #294 (line in Coconut source)
            return undraw_elem(x).__fmap__(const(Just(x)))  #294 (line in Coconut source)
        return StateT.__pure__(nothing)  #295 (line in Coconut source)


#: peekChar :: Monad m => Parser Text m (Maybe Char)
else:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Maybe[T.Any]', "return": 'Parser[T.Any, Maybe[T.Any]]'})  #292 (line in Coconut source)
    def _put_back(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #292 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
        if not _coconut_match_check_2:  #294 (line in Coconut source)
            if _coconut_match_args_len == 1:  #294 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #294 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #294 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #294 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_2 = True  #294 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #294 (line in Coconut source)
                        _coconut_match_check_2 = None  #294 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #294 (line in Coconut source)
            if _coconut_match_check_2:  #294 (line in Coconut source)
                x = _coconut_match_set_name_x  #294 (line in Coconut source)

                return _coconut_tail_call_of(undraw_elem(x).__fmap__)(const(Just(x)))  #294 (line in Coconut source)

        if not _coconut_match_check_2:  #295 (line in Coconut source)
            if _coconut_match_args_len == 1:  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_2 = True  #295 (line in Coconut source)
            if _coconut_match_check_2:  #295 (line in Coconut source)

                return _coconut_tail_call_of(StateT.__pure__)(nothing)  #295 (line in Coconut source)




        if not _coconut_match_check_2:  #292 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_back', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #292 (line in Coconut source)




peek_elem: Parser[T.Any, Maybe[T.Any]] = draw_elem.__bind__(_put_back)  #299 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)

#: isEndOfChars :: Monad m => Parser Text m Bool
is_end_of_elems: Parser[T.Any, bool] = peek_elem.__fmap__((_coconut_complex_partial(_coconut.operator.eq, {1: nothing}, 2, ())))  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)


# Lenses to the beginning:


@_coconut_tco  #308 (line in Coconut source)
def _cut(  #308 (line in Coconut source)
    length_of: _coconut.typing.Callable[[T.Any], int],  #309 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #310 (line in Coconut source)
    ) -> Producer[T.Any, Producer[T.Any, T.Any]]:  #311 (line in Coconut source)
    """The first part of p, given how much of a chunk is in it."""  #312 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_next(p), (lambda found: (  #313 (line in Coconut source)
        _cut_chunk(length_of, *found.x) if (isinstance)(found, Right)  #314 (line in Coconut source)
        else _Return(_Return(found.x)))))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #308 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def _cut_chunk(  #319 (line in Coconut source)
    length_of: _coconut.typing.Callable[[T.Any], int],  #320 (line in Coconut source)
    xs: T.Any,  #321 (line in Coconut source)
    rest: Producer[T.Any, T.Any]  #322 (line in Coconut source)
    ) -> Producer[T.Any, Producer[T.Any, T.Any]]:  #323 (line in Coconut source)
    _coconut_where_n_1 = length_of(xs)  #327 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_some(xs[:_coconut_where_n_1]), (lambda _: (  #324 (line in Coconut source)
        _cut(length_of, rest) if _coconut_where_n_1 == len(xs) else _Return((seqM)(yield_(xs[_coconut_where_n_1:]), rest)))))  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut_chunk)  #319 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def _split_at(  #330 (line in Coconut source)
    n: int,  #331 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #332 (line in Coconut source)
    ) -> Producer[T.Any, Producer[T.Any, T.Any]]:  #333 (line in Coconut source)
    if n <= 0:  #334 (line in Coconut source)
        return _coconut_tail_call_of(_Return)(p)  #334 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_next(p), (lambda found: (  #334 (line in Coconut source)
        _split_chunk(n, *found.x) if (isinstance)(found, Right)  #335 (line in Coconut source)
        else _Return(_Return(found.x)))))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_at)  #330 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def _split_chunk(  #340 (line in Coconut source)
    n: int,  #341 (line in Coconut source)
    xs: T.Any,  #342 (line in Coconut source)
    rest: Producer[T.Any, T.Any]  #343 (line in Coconut source)
    ) -> Producer[T.Any, Producer[T.Any, T.Any]]:  #344 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_some(xs[:n]), (lambda _: (  #345 (line in Coconut source)
        _split_at(n - len(xs), rest) if n >= len(xs)  #346 (line in Coconut source)
        else _Return((seqM)(yield_(xs[n:]), rest)))))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_chunk)  #340 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def splitAt(n: int) -> Lens:  #351 (line in Coconut source)
    """
    splitAt :: (Monad m, Integral n) => n -> Lens' (Producer Text m r) (Producer Text m (Producer Text m r))
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(splitting)(_coconut_partial(_split_at, n))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #351 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _span(pred: _coconut.typing.Callable[[Elem], T.Any], p: Producer[T.Any, T.Any]) -> Producer[T.Any, T.Any]:  #358 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_coconut_partial(_length_of, pred), p)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #358 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[Elem], T.Any]) -> Lens:  #362 (line in Coconut source)
    """
    span :: Monad m => (Char -> Bool) -> Lens' (Producer Text m r) (Producer Text m (Producer Text m r))
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(splitting)(_coconut_partial(_span, pred))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _break(pred: _coconut.typing.Callable[[Elem], T.Any], p: Producer[T.Any, T.Any]) -> Producer[T.Any, T.Any]:  #369 (line in Coconut source)
    return _coconut_tail_call_of(_span)(lambda x: not pred(x), p)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break)  #369 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[Elem], T.Any]) -> Lens:  #373 (line in Coconut source)
    """
    break :: Monad m => (Char -> Bool) -> Lens' (Producer Text m r) (Producer Text m (Producer Text m r))
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(splitting)(_coconut_partial(_break, pred))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #373 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def _break_on(  #380 (line in Coconut source)
    needle: T.Any,  #381 (line in Coconut source)
    held: T.Any,  #382 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #383 (line in Coconut source)
    ) -> Producer[T.Any, Producer[T.Any, T.Any]]:  #384 (line in Coconut source)
    """held is the end of what came before p, which needle could start in."""  #385 (line in Coconut source)
    found = held.find(needle)  #386 (line in Coconut source)
    if found >= 0:  #387 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_some(held[:found]), (lambda _: _Return((seqM)(yield_(held[found:]), p))))  #388 (line in Coconut source)
    done = max(0, len(held) - len(needle) + 1)  #389 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(_some(held[:done]), (lambda _: _next(p))), (lambda more: (  #390 (line in Coconut source)
        _break_on(needle, held[done:] + more.x[0], more.x[1])  #391 (line in Coconut source)
        if (isinstance)(more, Right) else  #392 (line in Coconut source)
        (bind)(_some(held[done:]), (lambda _: _Return(_Return(more.x)))))))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break_on)  #380 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def breakOn(needle: T.Any) -> Lens:  #397 (line in Coconut source)
    """
    breakOn :: Monad m => ByteString -> Lens' (Producer ByteString m x) (Producer ByteString m (Producer ByteString m x))
    -- until needle, which the rest starts with
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(splitting)(_coconut_partial(_break_on, needle, needle[:0]))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOn)  #397 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def _first_group(  #405 (line in Coconut source)
    equals: _coconut.typing.Callable[[Elem, Elem], T.Any],  #406 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #407 (line in Coconut source)
    ) -> Producer[T.Any, Producer[T.Any, T.Any]]:  #408 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(_next_some(p)), (lambda found: (  #409 (line in Coconut source)
        _span(_coconut_partial(equals, found.x[0][0]), (seqM)(yield_(found.x[0]), found.x[1])) if  #410 (line in Coconut source)
        (isinstance)(found, Right) else _Return(_Return(found.x)))))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_group)  #405 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def groupBy(equals: _coconut.typing.Callable[[Elem, Elem], T.Any]) -> Lens:  #415 (line in Coconut source)
    """
    groupBy :: Monad m => (Char -> Char -> Bool) -> Lens' (Producer Text m r) (Producer Text m (Producer Text m r))
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(splitting)(_coconut_partial(_first_group, equals))  #419 (line in Coconut source)


#: group :: Monad m => Lens' (Producer Text m r) (Producer Text m (Producer Text m r))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #415 (line in Coconut source)


group: Lens = groupBy((_coconut.operator.eq))  #423 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)

#: word :: Monad m => Lens' (Producer Text m r) (Producer Text m (Producer Text m r))
#: -- a word, and the spaces before it
word: Lens = splitting(lambda p: (bind)(_span(is_space, p), _coconut_partial(_break, is_space)))  #427 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #427 (line in Coconut source)


def _line_length(xs: T.Any) -> int:  #430 (line in Coconut source)
    _coconut_where_found_0 = xs.find("\n" if (_coconut.isinstance)(xs, str) else b"\n")  #432 (line in Coconut source)


    #: line :: Monad m => Lens' (Producer Text m r) (Producer Text m (Producer Text m r))
    return _coconut_where_found_0 if _coconut_where_found_0 >= 0 else len(xs)  #431 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_length)  #430 (line in Coconut source)


line: Lens = splitting(_coconut_partial(_cut, _line_length))  #436 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #436 (line in Coconut source)


# Transformations:


@_coconut_tco  #442 (line in Coconut source)
def _without(  #442 (line in Coconut source)
    split: _coconut.typing.Callable[[Producer[T.Any, T.Any]], Producer[T.Any, Producer[T.Any, T.Any]]],  #443 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #444 (line in Coconut source)
    ) -> Producer[T.Any, T.Any]:  #445 (line in Coconut source)
    """What's left of p, once it gets to that."""  #446 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(_Return(()), (lambda _: _Action(_drained(split(p))))), ident)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #442 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def drop(n: int, p: Producer[T.Any, T.Any]) -> Producer[T.Any, T.Any]:  #450 (line in Coconut source)
    """
    drop :: (Monad m, Integral n) => n -> Producer Text m r -> Producer Text m r
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of(_without)(_coconut_partial(_split_at, n), p)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #450 (line in Coconut source)


@_coconut_tco  #457 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[Elem], T.Any], p: Producer[T.Any, T.Any]) -> Producer[T.Any, T.Any]:  #457 (line in Coconut source)
    """
    dropWhile :: Monad m => (Char -> Bool) -> Producer Text m r -> Producer Text m r
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of(_without)(_coconut_partial(_span, pred), p)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #457 (line in Coconut source)


@_coconut_tco  #464 (line in Coconut source)
def intersperse(x: Elem, p: Producer[T.Any, T.Any]) -> Producer[T.Any, T.Any]:  #464 (line in Coconut source)
    """
    intersperse :: Monad m => Char -> Producer Text m r -> Producer Text m r
    """  #467 (line in Coconut source)
    _coconut_where_sep_0 = singleton(x)  #469 (line in Coconut source)


    return _coconut_tail_call_of(_interspersed)(_coconut_where_sep_0[:0], _coconut_where_sep_0, p)  #468 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #464 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def _interspersed(  #472 (line in Coconut source)
    before: T.Any,  #473 (line in Coconut source)
    sep: T.Any,  #474 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #475 (line in Coconut source)
    ) -> Producer[T.Any, T.Any]:  #476 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(_next_some(p)), (lambda found:  #477 (line in Coconut source)
        ((bind)(yield_(before + sep.join(_builtins.map(singleton, found.x[0]))),  #478 (line in Coconut source)
            (lambda _: _interspersed(sep, sep, found.x[1]))) if  #479 (line in Coconut source)
        (isinstance)(found, Right) else _Return(found.x))))  #481 (line in Coconut source)


#: how many elements pack puts in a chunk
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interspersed)  #472 (line in Coconut source)


_CHUNK_SIZE = 16384  #486 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def _pack(p: Producer[Elem, T.Any]) -> Producer[T.Any, T.Any]:  #489 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    def _coconut_lambda_0(xs):  #493 (line in Coconut source)
        return _coconut_tail_call_of(_like)("" if (_coconut.isinstance)(xs[0], str) else b"", xs)  #493 (line in Coconut source)

    return _coconut_tail_call_of(folds)(  #490 (line in Coconut source)
        lambda acc, x: (x, acc),  #491 (line in Coconut source)
        T.cast(T.Any, None),  #492 (line in Coconut source)
        _coconut_base_compose(_P._reversed, ((_coconut_lambda_0), 0, False)),  #493 (line in Coconut source)
        view(_chunks_of(_CHUNK_SIZE), p))  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pack)  #489 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def _unpack(p: Producer[T.Any, T.Any]) -> Producer[Elem, T.Any]:  #498 (line in Coconut source)
    return _coconut_tail_call_of(for_)(p, each)  #498 (line in Coconut source)


#: pack :: Monad m => Lens' (Producer Char m r) (Producer Text m r)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpack)  #498 (line in Coconut source)


pack: Lens = lens(_pack, lambda _, p: _unpack(p))  #502 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #502 (line in Coconut source)

#: unpack :: Monad m => Lens' (Producer Text m r) (Producer Char m r)
unpack: Lens = lens(_unpack, lambda _, p: _pack(p))  #505 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #505 (line in Coconut source)


# Groups:


@_coconut_tco  #511 (line in Coconut source)
def _freed(go_on: _coconut.typing.Callable[[T.Any], T.Any], found: Either[T.Any, T.Any]) -> T.Any:  #511 (line in Coconut source)
    """A group that go_on makes of what was found, or the end."""  #512 (line in Coconut source)
    if (isinstance)(found, Right):  #513 (line in Coconut source)
        return _coconut_tail_call_of(Free)(go_on(*found.x))  #513 (line in Coconut source)
    return _coconut_tail_call_of(Pure)(found.x)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_freed)  #511 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def _grouped(  #516 (line in Coconut source)
    first: _coconut.typing.Callable[[Producer[T.Any, T.Any]], Producer[T.Any, Producer[T.Any, T.Any]]],  #517 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #518 (line in Coconut source)
    ) -> FreeT:  #519 (line in Coconut source)
    """Groups, each of which first finds, for as long as there's anything left."""  #520 (line in Coconut source)
    return _coconut_tail_call_of(FreeT)(fmap(  #521 (line in Coconut source)
        _coconut_lambda_partial(_freed, lambda xs, rest:  #522 (line in Coconut source)
            (first((seqM)(yield_(xs), rest)).__fmap__(_coconut_partial(_grouped, first)))),  #523 (line in Coconut source)
        _next_some(p)))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #516 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def chunksOf(n: int) -> Lens:  #529 (line in Coconut source)
    """
    chunksOf :: (Monad m, Integral n) => n -> Lens' (Producer Text m r) (FreeT (Producer Text m) m r)
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(_grouped, _coconut_partial(_split_at, n)), lambda _, groups: concats(groups))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #529 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def chunksOf_(n: int, p: Producer[T.Any, T.Any]) -> Producer[T.Any, T.Any]:  #536 (line in Coconut source)
    """
    chunksOf' :: (Monad m, Integral n) => n -> Producer ByteString m r -> Producer ByteString m r
    -- the same, in chunks of n
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(folds)(  #541 (line in Coconut source)
        lambda acc, xs: (xs, acc),  #542 (line in Coconut source)
        T.cast(T.Any, None),  #543 (line in Coconut source)
        _coconut_base_compose(_P._reversed, ((lambda xs: xs[0][:0].join(xs)), 0, False)),  #544 (line in Coconut source)
        _grouped(_coconut_partial(_split_at, n), p))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf_)  #536 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def groupsBy(equals: _coconut.typing.Callable[[Elem, Elem], T.Any]) -> Lens:  #549 (line in Coconut source)
    """
    groupsBy :: Monad m => (Char -> Char -> Bool) -> Lens' (Producer Text m x) (FreeT (Producer Text m) m x)
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(_grouped, _coconut_partial(_first_group, equals)), lambda _, groups: concats(groups))  #553 (line in Coconut source)


#: groups :: Monad m => Lens' (Producer Text m x) (FreeT (Producer Text m) m x)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupsBy)  #549 (line in Coconut source)


groups: Lens = groupsBy((_coconut.operator.eq))  #557 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #557 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def splitsWith(pred: _coconut.typing.Callable[[Elem], T.Any], p: Producer[T.Any, T.Any]) -> FreeT:  #560 (line in Coconut source)
    """
    splitsWith :: Monad m => (Char -> Bool) -> Producer Text m r -> FreeT (Producer Text m) m r
    -- what's between those that pred is true of
    """  #564 (line in Coconut source)
    @_coconut_tco  #565 (line in Coconut source)
    def _coconut_where_part_0(q: Producer[T.Any, T.Any]) -> Producer[T.Any, FreeT]:  #568 (line in Coconut source)
        return _coconut_tail_call_of(_break(pred, q).__fmap__)(lambda rest: FreeT(fmap(  #569 (line in Coconut source)
            _coconut_lambda_partial(_freed, lambda _sep, after: _coconut_where_part_0(after)), next_elem(rest))))  #570 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_part_0, None, lambda: {"Producer": lambda: Producer, "T": lambda: T, "FreeT": lambda: FreeT})  #568 (line in Coconut source)


    return _coconut_tail_call_of(FreeT)(fmap(  #565 (line in Coconut source)
        _coconut_lambda_partial(_freed, lambda xs, rest: _coconut_where_part_0((seqM)(yield_(xs), rest))), _next_some(p)))  #566 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitsWith)  #560 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def splits(x: Elem) -> Lens:  #574 (line in Coconut source)
    """
    splits :: Monad m => Char -> Lens' (Producer Text m r) (FreeT (Producer Text m) m r)
    -- what's between x and x
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(  #579 (line in Coconut source)
        splitsWith, (_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ()))), lambda _, groups: intercalates(yield_(singleton(x)), groups))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splits)  #574 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def splitOn(needle: T.Any) -> Lens:  #584 (line in Coconut source)
    """
    splitOn :: Monad m => ByteString -> Lens' (Producer ByteString m x) (FreeT (Producer ByteString m) m x)
    """  #587 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_lambda_partial(  #588 (line in Coconut source)
        _grouped, lambda p: (  #589 (line in Coconut source)
            _break_on(needle, needle[:0], p).__fmap__(_coconut_partial(drop, len(needle))))),  #590 (line in Coconut source)
        lambda _, groups: intercalates(yield_(needle), groups))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOn)  #584 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def _lines(p: Producer[T.Any, T.Any]) -> FreeT:  #596 (line in Coconut source)
    return _coconut_tail_call_of(FreeT)(fmap(  #596 (line in Coconut source)
        _coconut_lambda_partial(_freed, lambda xs, rest: (  #597 (line in Coconut source)
            _cut(_line_length, (seqM)(yield_(xs), rest)).__fmap__(_lines_after))),  #598 (line in Coconut source)
        _next_some(p)))  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #596 (line in Coconut source)


@_coconut_tco  #604 (line in Coconut source)
def _lines_after(p: Producer[T.Any, T.Any]) -> FreeT:  #604 (line in Coconut source)
    """The lines after the newline that p starts with."""  #605 (line in Coconut source)
    return _coconut_tail_call_of(FreeT)((bind)(next_elem(p), (lambda found: (  #606 (line in Coconut source)
        runFreeT(_lines(found.x[1])) if (isinstance)(found, Right) else pure(Pure(found.x))))))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines_after)  #604 (line in Coconut source)


def lines_and_unlines(newline: T.Any) -> (_coconut.typing.Tuple[Lens, Lens]):  #611 (line in Coconut source)
    """
    lines :: Monad m => Lens' (Producer Text m r) (FreeT (Producer Text m) m r)
    unlines :: Monad m => Lens' (FreeT (Producer Text m) m r) (Producer Text m r)
    """  #615 (line in Coconut source)
    @_coconut_tco  #616 (line in Coconut source)
    def _coconut_where_joined_0(groups: FreeT) -> Producer[T.Any, T.Any]:  #620 (line in Coconut source)
        return _coconut_tail_call_of(concats)(maps(  #621 (line in Coconut source)
            lambda group: (bind)(group, (lambda r: yield_(newline).__fmap__(const(r)))), groups))  #622 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_joined_0, None, lambda: {"FreeT": lambda: FreeT, "Producer": lambda: Producer, "T": lambda: T})  #620 (line in Coconut source)


    return (  #616 (line in Coconut source)
        lens(_lines, lambda _, groups: _coconut_where_joined_0(groups)),  #617 (line in Coconut source)
        lens(_coconut_where_joined_0, lambda _, p: _lines(p)))  #618 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines_and_unlines)  #611 (line in Coconut source)


@_coconut_tco  #626 (line in Coconut source)
def words(p: Producer[T.Any, T.Any]) -> FreeT:  #626 (line in Coconut source)
    """
    words :: Monad m => Producer ByteString m x -> FreeT (Producer ByteString m) m x
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(FreeT)(fmap(  #630 (line in Coconut source)
        _coconut_lambda_partial(_freed, lambda xs, rest: (  #631 (line in Coconut source)
            _break(is_space, (seqM)(yield_(xs), rest)).__fmap__(words))),  #632 (line in Coconut source)
        _next_some(dropWhile(is_space, p))))  #634 (line in Coconut source)


# Input and output:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #626 (line in Coconut source)


@_coconut_tco  #641 (line in Coconut source)
def until_empty(read: T.Any) -> Producer[T.Any, Unit]:  #641 (line in Coconut source)
    """What the IO action read gives, until that's empty."""  #642 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(liftIO(read)),  #643 (line in Coconut source)
        (lambda xs: (bind)(yield_(xs), (lambda _: until_empty(read))) if xs else _Return(())))  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(until_empty)  #641 (line in Coconut source)


@_coconut_tco  #648 (line in Coconut source)
def while_read(write: _coconut.typing.Callable[[T.Any], T.Any]) -> Consumer[T.Any, Unit]:  #648 (line in Coconut source)
    """Writes what it gets, for as long as anything reads that."""  #649 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(await_, (lambda xs: _Action(liftIO(_still_read(write(xs)))))),  #650 (line in Coconut source)
        (lambda go_on: while_read(write) if go_on else _Return(())))  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(while_read)  #648 (line in Coconut source)


@_coconut_tco  #655 (line in Coconut source)
def _still_read(action: T.Any) -> T.Any:  #655 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(  #656 (line in Coconut source)
        lambda err: Just(err) if isResourceVanishedError(err) else nothing,  #657 (line in Coconut source)
        action.__fmap__(const(True)),  #658 (line in Coconut source)
        lambda _: pure(False))  #659 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_still_read)  #655 (line in Coconut source)
