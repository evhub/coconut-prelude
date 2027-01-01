#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x18e8a717

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Conduit/Combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Conduit.Combinators: the sources, sinks, and transformers of the conduit
package. Import it qualified, as most of its names are also Coconut's or the
Prelude's, or import them from prelude.Conduit, where those end in a C:

    import prelude.Data.Conduit.Combinators as C

    runConduitRes(
        C.sourceFile("access.log") .| C.decodeUtf8 .| C.linesUnbounded
        .| C.filter((" 404 " in .)) .| C.length()
    )

The functions that end in an E work on the elements of a stream of chunks (strs,
bytes, or lists): sumE() adds up all of the numbers in a stream of lists.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

import prelude.Data.ByteString as _B  #19 (line in Coconut source)
import prelude.System.IO as _IO  #20 (line in Coconut source)
from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.classes import mempty  #21 (line in Coconut source)
from prelude.base.classes import mappend  #21 (line in Coconut source)
from prelude.base.classes import mconcat  #21 (line in Coconut source)
from prelude.base.classes import seqM  #21 (line in Coconut source)
from prelude.base.classes import liftIO  #21 (line in Coconut source)
from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.base.classes import empty  #21 (line in Coconut source)
from prelude.base.classes import alt  #21 (line in Coconut source)
from prelude.base.enum import enumFromTo as _enumFromTo  #33 (line in Coconut source)
from prelude.base.foldable import traverse  #34 (line in Coconut source)
from prelude.base.foldable import toList  #34 (line in Coconut source)
from prelude.base.io import IO  #35 (line in Coconut source)
from prelude.base.io import unIO  #35 (line in Coconut source)
from prelude.base.io import print as _print  #35 (line in Coconut source)
from prelude.base.types import Unit  #36 (line in Coconut source)
from prelude.base.types import Maybe  #36 (line in Coconut source)
from prelude.base.types import Just  #36 (line in Coconut source)
from prelude.base.types import maybe  #36 (line in Coconut source)
from prelude.base.types import nothing  #36 (line in Coconut source)
from prelude.base.types import Either  #36 (line in Coconut source)
from prelude.base.types import Left  #36 (line in Coconut source)
from prelude.base.types import Right  #36 (line in Coconut source)
from prelude.Control.Exception import bracket  #37 (line in Coconut source)
from prelude.Control.Exception import catch  #37 (line in Coconut source)
from prelude.Control.Exception import finally_  #37 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import control  #38 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  #39 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #40 (line in Coconut source)
from prelude.Data.ByteString.Builder import hPutBuilder  #40 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #40 (line in Coconut source)
from prelude.Data.Text.Encoding import Some  #41 (line in Coconut source)
from prelude.Data.Text.Encoding import streamDecodeUtf8  #41 (line in Coconut source)
from prelude.Data.Text.Encoding import streamDecodeUtf8With  #41 (line in Coconut source)
from prelude.Data.Text.Encoding.Error import lenientDecode  #42 (line in Coconut source)
from prelude.System.Directory import doesDirectoryExist  #43 (line in Coconut source)
from prelude.System.Directory import doesFileExist  #43 (line in Coconut source)
from prelude.System.Directory import getTemporaryDirectory  #43 (line in Coconut source)
from prelude.System.Directory import listDirectory  #43 (line in Coconut source)
from prelude.System.Directory import pathIsSymbolicLink  #43 (line in Coconut source)
from prelude.System.Directory import removeFile  #43 (line in Coconut source)
from prelude.System.Directory import renameFile  #43 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #52 (line in Coconut source)
from prelude.System.FilePath import takeFileName  #52 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #52 (line in Coconut source)
from prelude.Data.Conduit import Chunk  #53 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #53 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #53 (line in Coconut source)
from prelude.Data.Conduit import Flush  #53 (line in Coconut source)
from prelude.Data.Conduit import Sink  #53 (line in Coconut source)
from prelude.Data.Conduit import Source  #53 (line in Coconut source)
from prelude.Data.Conduit import SealedConduitT  #53 (line in Coconut source)
from prelude.Data.Conduit import awaitForever  #53 (line in Coconut source)
from prelude.Data.Conduit import await_  #53 (line in Coconut source)
from prelude.Data.Conduit import bracketP  #53 (line in Coconut source)
from prelude.Data.Conduit import connectResume  #53 (line in Coconut source)
from prelude.Data.Conduit import fuse  #53 (line in Coconut source)
from prelude.Data.Conduit import leftover  #53 (line in Coconut source)
from prelude.Data.Conduit import sealConduitT  #53 (line in Coconut source)
from prelude.Data.Conduit import _Action  #53 (line in Coconut source)
from prelude.Data.Conduit import _await_with  #53 (line in Coconut source)
from prelude.Data.Conduit import _cells  #53 (line in Coconut source)
from prelude.Data.Conduit import _done  #53 (line in Coconut source)
from prelude.Data.Conduit import _in_order  #53 (line in Coconut source)
from prelude.Data.Conduit import _maybe_do  #53 (line in Coconut source)
from prelude.Data.Conduit import _Return  #53 (line in Coconut source)
from prelude.Data.Conduit import _Then  #53 (line in Coconut source)
from prelude.Data.Conduit import _Under  #53 (line in Coconut source)
from prelude.Data.Conduit import _Yield  #53 (line in Coconut source)

if TYPE_CHECKING:  #80 (line in Coconut source)
    _C = _coconut.TypeAliasType("_C", 'ConduitT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    _C = _coconut_type_alias('_C', 'ConduitT[T.Any, T.Any, T.Any]', _coconut.globals())  #80 (line in Coconut source)

#: a str, bytes, or list
if TYPE_CHECKING:  #82 (line in Coconut source)
    _Chunk = _coconut.TypeAliasType("_Chunk", 'T.Any')  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _Chunk = _coconut_type_alias('_Chunk', 'T.Any', _coconut.globals())  #82 (line in Coconut source)


_chunkSize = 32752  #84 (line in Coconut source)

_none: Maybe[T.Any] = nothing  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _then(p: _C, rest: _coconut.typing.Callable[[], _C]) -> _C:  #89 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(p, _Then(lambda _: rest()))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #89 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _on_input(func: _coconut.typing.Callable[[T.Any], _C]) -> _C:  #92 (line in Coconut source)
    """func on the next input, if there is one."""  #93 (line in Coconut source)
    return _coconut_tail_call_of(_await_with)(_coconut_partial(_maybe_do, func))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_input)  #92 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def _yield_chunk(x: _Chunk) -> _C:  #97 (line in Coconut source)
    if x:  #97 (line in Coconut source)
        return _coconut_tail_call_of(_Yield)(x)  #97 (line in Coconut source)
    return _done  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yield_chunk)  #97 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _leave(x: _Chunk) -> _C:  #100 (line in Coconut source)
    if x:  #100 (line in Coconut source)
        return _coconut_tail_call_of(leftover)(x)  #100 (line in Coconut source)
    return _done  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leave)  #100 (line in Coconut source)


def _run_length(pred: _coconut.typing.Callable[[T.Any], bool], x: _Chunk) -> int:  #103 (line in Coconut source)
    """How many elements at the start of x pred holds for."""  #104 (line in Coconut source)
    return next((i for i, y in enumerate(x) if not pred(y)), len(x))  #105 (line in Coconut source)


# Sources:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_length)  #103 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def yieldMany(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> Source[_coconut_typevar_A_0]:  #111 (line in Coconut source)
    """
    yieldMany :: (Monad m, MonoFoldable mono) => mono -> ConduitT i (Element mono) m ()
    -- each element of any iterable, which can be infinite
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_in_order)(_Yield, toList(xs))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yieldMany)  #111 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def unfold(func: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0])]], state: _coconut_typevar_B_0) -> Source[_coconut_typevar_A_1]:  #119 (line in Coconut source)
    """
    unfold :: Monad m => (b -> Maybe (a, b)) -> b -> ConduitT i a m ()
    """  #122 (line in Coconut source)
    _coconut_match_to_0 = func(state)  #123 (line in Coconut source)
    _coconut_match_check_0 = False  #123 (line in Coconut source)
    if TYPE_CHECKING:  #123 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #123 (line in Coconut source)
        _coconut_match_set_name_new_state = _coconut.unmatched  #123 (line in Coconut source)
        x = _coconut.unmatched  #123 (line in Coconut source)
        new_state = _coconut.unmatched  #123 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #123 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #123 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #123 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #123 (line in Coconut source)
                _coconut_match_set_name_new_state = _coconut_match_temp_1[1]  #123 (line in Coconut source)
                _coconut_match_check_0 = True  #123 (line in Coconut source)
    if _coconut_match_check_0:  #123 (line in Coconut source)
        x = _coconut_match_set_name_x  #123 (line in Coconut source)
        new_state = _coconut_match_set_name_new_state  #123 (line in Coconut source)
    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #123 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Just((x, new_state)) in func(state):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)
    if _coconut_match_check_0:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_Yield(x), lambda: unfold(func, new_state))  #124 (line in Coconut source)
    return _done  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #119 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def enumFromTo(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> Source[_coconut_typevar_A_2]:  #128 (line in Coconut source)
    """
    enumFromTo :: (Monad m, Enum a, Ord a) => a -> a -> ConduitT i a m ()
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(yieldMany)(_enumFromTo(x, y))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromTo)  #128 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_A_3], x: _coconut_typevar_A_3) -> Source[_coconut_typevar_A_3]:  #135 (line in Coconut source)
    """
    iterate :: Monad m => (a -> a) -> a -> ConduitT i a m ()
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_Yield(x), lambda: iterate(func, func(x)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #135 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def repeat(x: _coconut_typevar_A_4) -> Source[_coconut_typevar_A_4]:  #142 (line in Coconut source)
    """
    repeat :: Monad m => a -> ConduitT i a m ()
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_Yield(x), lambda: repeat(x))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #142 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def replicate(n: int, x: _coconut_typevar_A_5) -> Source[_coconut_typevar_A_5]:  #149 (line in Coconut source)
    """
    replicate :: Monad m => Int -> a -> ConduitT i a m ()
    """  #152 (line in Coconut source)
    if n > 0:  #153 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_Yield(x), lambda: replicate(n - 1, x))  #153 (line in Coconut source)
    return _done  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #149 (line in Coconut source)


sourceLazy = yieldMany  #156 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def repeatM(m: T.Any) -> Source[T.Any]:  #159 (line in Coconut source)
    """
    repeatM :: Monad m => m a -> ConduitT i a m ()
    -- the results of running m again and again
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(repeatWhileM)(m, const(True))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatM)  #159 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def repeatWhileM(m: T.Any, pred: _coconut.typing.Callable[[T.Any], bool]) -> Source[T.Any]:  #167 (line in Coconut source)
    """
    repeatWhileM :: Monad m => m a -> (a -> Bool) -> ConduitT i a m ()
    -- repeatM, until pred is False for a result, which isn't yielded
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_run)(m, lambda x: _then(_Yield(x), lambda: repeatWhileM(m, pred)) if pred(x) else _done)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatWhileM)  #167 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _run(m: T.Any, func: _coconut.typing.Callable[[T.Any], _C]) -> _C:  #175 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(_Action(m), _Then(func))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #175 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def replicateM(n: int, m: T.Any) -> Source[T.Any]:  #178 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> ConduitT i a m ()
    """  #181 (line in Coconut source)
    if n > 0:  #182 (line in Coconut source)
        return _coconut_tail_call_of(_run)(m, lambda x: _then(_Yield(x), lambda: replicateM(n - 1, m)))  #182 (line in Coconut source)
    return _done  #182 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #178 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def sourceFile(path: str) -> Source[bytes]:  #188 (line in Coconut source)
    """
    sourceFile :: MonadResource m => FilePath -> ConduitT i ByteString m ()
    -- the contents of a file, in chunks; run it with runConduitRes
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(sourceIOHandle)(_IO.openBinaryFile(path, _IO.ReadMode()))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceFile)  #188 (line in Coconut source)


sourceFileBS = sourceFile  #196 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def sourceHandle(handle: T.Any) -> Source[bytes]:  #199 (line in Coconut source)
    """
    sourceHandle :: MonadIO m => Handle -> ConduitT i ByteString m ()
    -- (doesn't close the handle)
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(repeatWhileM)(liftIO(_B.hGetSome(handle, _chunkSize)), bool)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceHandle)  #199 (line in Coconut source)


sourceHandleUnsafe = sourceHandle  #207 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def sourceIOHandle(open: IO[T.Any]) -> Source[bytes]:  #210 (line in Coconut source)
    """
    sourceIOHandle :: MonadResource m => IO Handle -> ConduitT i ByteString m ()
    -- opens a handle when it's needed, and closes it as soon as it isn't
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(bracketP)(open, _IO.hClose, sourceHandle)  #215 (line in Coconut source)


#: stdin :: MonadIO m => ConduitT i ByteString m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceIOHandle)  #210 (line in Coconut source)


stdin: Source[bytes] = sourceHandle(_IO.stdin)  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #219 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def withSourceFile(path: str, use: _coconut.typing.Callable[[Source[bytes]], T.Any]) -> T.Any:  #222 (line in Coconut source)
    """
    withSourceFile :: (MonadUnliftIO m, MonadIO n) => FilePath -> (ConduitM i ByteString n () -> m a) -> m a
    -- sourceFile, without a ResourceT
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(control)(  #227 (line in Coconut source)
        lambda run: _IO.withBinaryFile(path, _IO.ReadMode(), _coconut_base_compose(sourceHandle, (use, 0, False), (run, 0, False))))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSourceFile)  #222 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def sourceDirectory(path: str) -> Source[str]:  #232 (line in Coconut source)
    """
    sourceDirectory :: MonadResource m => FilePath -> ConduitT i FilePath m ()
    -- the paths of what's in a directory, files and directories alike
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(_run)(  #237 (line in Coconut source)
        liftIO(listDirectory(path)),  #238 (line in Coconut source)
        lambda names: yieldMany([(_coconut_op_U3c_U2f_U3e)(path, name) for name in names]))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceDirectory)  #232 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def sourceDirectoryDeep(followSymlinks: bool, path: str) -> Source[str]:  #243 (line in Coconut source)
    """
    sourceDirectoryDeep :: MonadResource m => Bool -> FilePath -> ConduitT i FilePath m ()
    -- the paths of all of the files in a directory and the ones inside of it
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(sourceDirectory(path), awaitForever(_coconut_partial(_deeper, followSymlinks)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceDirectoryDeep)  #243 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _deeper(followSymlinks: bool, path: str) -> _C:  #251 (line in Coconut source)
    if TYPE_CHECKING:  #253 (line in Coconut source)
        @_coconut_tco  #253 (line in Coconut source)
        def _coconut_where_found_0(kind: (_coconut.typing.Tuple[bool, bool, bool])) -> _C:  #253 (line in Coconut source)

            _coconut.must_not_be_text(_coconut.matched_text((kind,)))  #255 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.abc.Sequence) and _coconut.len(kind) == 3 and _coconut.bool():  #255 (line in Coconut source)
                _coconut_case_item_0 = kind[0]  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.bool) and _coconut_case_item_0 is True  #255 (line in Coconut source)
                return _Yield(path)  #255 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((kind,)))  #256 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.abc.Sequence) and _coconut.len(kind) == 3 and _coconut.bool():  #256 (line in Coconut source)
                _coconut_case_item_1 = kind[1]  # pyright: ignore[reportGeneralTypeIssues]  #256 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, _coconut.bool) and _coconut_case_item_1 is True  #256 (line in Coconut source)
                link = kind[2]  # pyright: ignore[reportGeneralTypeIssues]  #256 (line in Coconut source)
                return (_done  #257 (line in Coconut source)
                    if link and not followSymlinks  #258 (line in Coconut source)
                    else sourceDirectoryDeep(followSymlinks, path))  #259 (line in Coconut source)
            return _done  #261 (line in Coconut source)


    else:  #253 (line in Coconut source)
        @_coconut_tco  #253 (line in Coconut source)
        @_coconut_match_params('1 kind', {"kind": '(_coconut.typing.Tuple[bool, bool, bool])', "return": '_C'}, closure={"_coconut": lambda: _coconut, "bool": lambda: bool, "_C": lambda: _C})  #253 (line in Coconut source)
        def _coconut_where_found_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #253 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #253 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
            if not _coconut_match_check_1:  #255 (line in Coconut source)
                if not TYPE_CHECKING:  #255 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #255 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #255 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #255 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #255 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 3) and (_coconut_match_temp_2[0] is True):  #255 (line in Coconut source)
                            if not _coconut_match_kwargs:  #255 (line in Coconut source)
                                _coconut_match_check_1 = True  #255 (line in Coconut source)
                    if _coconut_match_check_1:  #255 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #255 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((True, _, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)

                        return _coconut_tail_call_of(_Yield)(path)  #255 (line in Coconut source)

            if not _coconut_match_check_1:  #256 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #258 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #256 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #256 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 3) and (_coconut_match_temp_3[1] is True):  #256 (line in Coconut source)
                            _coconut_match_set_name_link = _coconut_match_temp_3[2]  #256 (line in Coconut source)
                            if not _coconut_match_kwargs:  #256 (line in Coconut source)
                                _coconut_match_check_1 = True  #256 (line in Coconut source)
                    if _coconut_match_check_1:  #256 (line in Coconut source)
                        link = _coconut_match_set_name_link  #256 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #256 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, True, link))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #256 (line in Coconut source)

                        if link and not followSymlinks:  #258 (line in Coconut source)
                            return _done  #257 (line in Coconut source)
                        return _coconut_tail_call_of(sourceDirectoryDeep)(followSymlinks, path)  #259 (line in Coconut source)

            if not _coconut_match_check_1:  #261 (line in Coconut source)
                if _coconut_match_args_len == 1:  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_1 = True  #261 (line in Coconut source)
                if _coconut_match_check_1:  #261 (line in Coconut source)

                    return _done  #261 (line in Coconut source)



            if _coconut_match_check_1 is False:  #253 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def found', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)




    return _coconut_tail_call_of(_run)(liftIO(_kind(path)), _coconut_where_found_0)  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deeper)  #251 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _kind(path: str) -> IO[(_coconut.typing.Tuple[bool, bool, bool])]:  #264 (line in Coconut source)
    """Whether path is a file, a directory, and a symbolic link."""  #265 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #266 (line in Coconut source)
        lambda: (  #267 (line in Coconut source)
            unIO(doesFileExist(path)),  #268 (line in Coconut source)
            unIO(doesDirectoryExist(path)),  #269 (line in Coconut source)
            unIO(pathIsSymbolicLink(path))))  #270 (line in Coconut source)


# Sinks that gather all of the input:

#: sinkNull :: Monad m => ConduitT a o m ()
#: -- reads everything that's left, and ignores it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind)  #264 (line in Coconut source)


sinkNull: Sink[T.Any, Unit] = awaitForever(const(_done))  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _gather(func: _coconut.typing.Callable[[T.Any], T.Any], most: float, gathered: T.Any) -> _C:  #282 (line in Coconut source)
    """func on a list of the next inputs, given a linked list of the last ones."""  #283 (line in Coconut source)
    if most <= 0:  #284 (line in Coconut source)
        return _coconut_tail_call_of(_Return)(func(list(reversed(_cells(gathered)))))  #285 (line in Coconut source)
    if TYPE_CHECKING:  #287 (line in Coconut source)
        @_coconut_tco  #287 (line in Coconut source)
        def _coconut_where_on_input_0(x: Maybe[T.Any]) -> _C:  #287 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #289 (line in Coconut source)
                _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #289 (line in Coconut source)
                return _gather(func, most - 1, (_coconut_case_x_0, gathered))  #289 (line in Coconut source)
            return _gather(func, 0, gathered)  #290 (line in Coconut source)


    #: sinkList :: Monad m => ConduitT a o m [a]
    else:  #287 (line in Coconut source)
        @_coconut_tco  #287 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #287 (line in Coconut source)
        def _coconut_where_on_input_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #287 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
            if not _coconut_match_check_2:  #289 (line in Coconut source)
                if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #289 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #289 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #289 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #289 (line in Coconut source)
                            if not _coconut_match_kwargs:  #289 (line in Coconut source)
                                _coconut_match_check_2 = True  #289 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #289 (line in Coconut source)
                            _coconut_match_check_2 = None  #289 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #289 (line in Coconut source)
                if _coconut_match_check_2:  #289 (line in Coconut source)
                    x = _coconut_match_set_name_x  #289 (line in Coconut source)

                    return _coconut_tail_call_of(_gather)(func, most - 1, (x, gathered))  #289 (line in Coconut source)

            if not _coconut_match_check_2:  #290 (line in Coconut source)
                if _coconut_match_args_len == 1:  #290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #290 (line in Coconut source)
                        _coconut_match_check_2 = True  #290 (line in Coconut source)
                if _coconut_match_check_2:  #290 (line in Coconut source)

                    return _coconut_tail_call_of(_gather)(func, 0, gathered)  #290 (line in Coconut source)




            if not _coconut_match_check_2:  #287 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #287 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_0)  #286 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gather)  #282 (line in Coconut source)


sinkList: Sink[T.Any, T.List[T.Any]] = _gather(ident, float("inf"), ())  #294 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #294 (line in Coconut source)

#: sinkVector :: (Vector v a, PrimMonad m) => ConduitT a o m (v a)
#: -- (vectors are tuples)
sinkVector: Sink[T.Any, (...)] = _gather(tuple, float("inf"), ())  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def sinkVectorN(size: int) -> Sink[T.Any, (...)]:  #301 (line in Coconut source)
    """
    sinkVectorN :: (Vector v a, PrimMonad m) => Int -> ConduitT a o m (v a)
    -- a vector of size inputs at most
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(_gather)(tuple, size, ())  #306 (line in Coconut source)


#: sinkLazy :: (Monad m, LazySequence lazy strict) => ConduitT strict o m lazy
#: -- all of the chunks as one (or mempty if there aren't any)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkVectorN)  #301 (line in Coconut source)


sinkLazy: Sink[_Chunk, _Chunk] = _gather(mconcat, float("inf"), ())  #311 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #311 (line in Coconut source)

#: sinkLazyBuilder :: Monad m => ConduitT Builder o m LazyByteString
sinkLazyBuilder: Sink[Builder, bytes] = _gather(  #314 (line in Coconut source)
    lambda builders: toLazyByteString(reduce(mappend, builders, Builder.__mempty__())),  #315 (line in Coconut source)
    float("inf"), ())  #316 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #314 (line in Coconut source)


# Conduits that change each input:


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #324 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_1]) -> Conduit[_coconut_typevar_A_6, _coconut_typevar_B_1]:  #324 (line in Coconut source)
    """
    map :: Monad m => (a -> b) -> ConduitT a b m ()
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(_coconut_base_compose(func, (_Yield, 0, False)))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def mapE(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_Chunk, _Chunk]:  #331 (line in Coconut source)
    """
    mapE :: (Monad m, Functor f) => (a -> b) -> ConduitT (f a) (f b) m ()
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(map)(_coconut_partial(fmap, func))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapE)  #331 (line in Coconut source)


omapE = mapE  #338 (line in Coconut source)


#: concat :: (Monad m, MonoFoldable mono) => ConduitT mono (Element mono) m ()
#: -- yields each element of the inputs
concat: Conduit[_Chunk, T.Any] = awaitForever(yieldMany)  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #346 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def concatMap(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Iterable[_coconut_typevar_B_2]]) -> Conduit[_coconut_typevar_A_7, _coconut_typevar_B_2]:  #346 (line in Coconut source)
    """
    concatMap :: (Monad m, MonoFoldable mono) => (a -> mono) -> ConduitT a (Element mono) m ()
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(_coconut_base_compose(func, (yieldMany, 0, False)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #346 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def concatMapE(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_Chunk, T.Any]:  #353 (line in Coconut source)
    """
    concatMapE :: (Monad m, MonoFoldable mono, Monoid w) => (Element mono -> w) -> ConduitT mono w m ()
    -- yields what func gives for all of the elements of a chunk, combined
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(map)(lambda chunk: mconcat([func(x) for x in chunk]))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapE)  #353 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_8], bool]) -> Conduit[_coconut_typevar_A_8, _coconut_typevar_A_8]:  #361 (line in Coconut source)
    """
    filter :: Monad m => (a -> Bool) -> ConduitT a a m ()
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _Yield(x) if pred(x) else _done)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def filterE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Conduit[_Chunk, _Chunk]:  #368 (line in Coconut source)
    """
    filterE :: (IsSequence seq, Monad m) => (Element seq -> Bool) -> ConduitT seq seq m ()
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(map)(_coconut_partial(_filtered, pred))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterE)  #368 (line in Coconut source)


if TYPE_CHECKING:  #375 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    def _filtered(pred: _coconut.typing.Callable[[T.Any], bool], chunk: _Chunk) -> _Chunk:  #375 (line in Coconut source)

        if _coconut.isinstance(chunk, str):  #377 (line in Coconut source)
            _coconut_case_chunk_0 = chunk  #377 (line in Coconut source)
            return "".join([c for c in _coconut_case_chunk_0 if pred(c)])  #377 (line in Coconut source)
        return type(chunk)([x for x in chunk if pred(x)])  #378 (line in Coconut source)


else:  #375 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    @_coconut_match_params('0 pred, chunk', {"pred": '_coconut.typing.Callable[[T.Any], bool]', "chunk": '_Chunk', "return": '_Chunk'})  #375 (line in Coconut source)
    def _filtered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #375 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #375 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #375 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #375 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #375 (line in Coconut source)
        if not _coconut_match_check_3:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #377 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #377 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #377 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_6  #377 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, str):  #377 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_7  #377 (line in Coconut source)
                    if not _coconut_match_kwargs:  #377 (line in Coconut source)
                        _coconut_match_check_3 = True  #377 (line in Coconut source)
            if _coconut_match_check_3:  #377 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #377 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #377 (line in Coconut source)

                return "".join([c for c in chunk if pred(c)])  #377 (line in Coconut source)

        if not _coconut_match_check_3:  #378 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #378 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #378 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #378 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #378 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_8  #378 (line in Coconut source)
                _coconut_match_set_name_chunk = _coconut_match_temp_9  #378 (line in Coconut source)
                if not _coconut_match_kwargs:  #378 (line in Coconut source)
                    _coconut_match_check_3 = True  #378 (line in Coconut source)
            if _coconut_match_check_3:  #378 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #378 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #378 (line in Coconut source)

                return _coconut_tail_call_of(type(chunk))([x for x in chunk if pred(x)])  #378 (line in Coconut source)



        if _coconut_match_check_3 is False:  #375 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filtered', _coconut_match_args, _coconut_match_kwargs)  #375 (line in Coconut source)




@_coconut_tco  #381 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, T.Any]:  #381 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> ConduitT a b m ()
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _run(func(x), _Yield))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #381 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def mapME(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_Chunk, _Chunk]:  #388 (line in Coconut source)
    """
    mapME :: (Monad m, Traversable f) => (a -> m b) -> ConduitT (f a) (f b) m ()
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(_coconut_partial(traverse, func))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapME)  #388 (line in Coconut source)


omapME = mapME  #395 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def iterM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, T.Any]:  #398 (line in Coconut source)
    """
    iterM :: Monad m => (a -> m ()) -> ConduitT a a m ()
    -- runs an action on each input as it passes through
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _run(func(x), lambda _: _Yield(x)))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterM)  #398 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def concatMapM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, T.Any]:  #406 (line in Coconut source)
    """
    concatMapM :: (Monad m, MonoFoldable mono) => (a -> m mono) -> ConduitT a (Element mono) m ()
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _run(func(x), yieldMany))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapM)  #406 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def filterM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, T.Any]:  #413 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> ConduitT a a m ()
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _run(func(x), lambda keep: _Yield(x) if keep else _done))  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #413 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def filterME(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_Chunk, _Chunk]:  #420 (line in Coconut source)
    """
    filterME :: (Monad m, IsSequence seq) => (Element seq -> m Bool) -> ConduitT seq seq m ()
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(  #424 (line in Coconut source)
        lambda chunk: _run(traverse(func, list(chunk)), lambda keeps: _Yield(_kept(chunk, keeps))))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterME)  #420 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def _kept(chunk: _Chunk, keeps: T.Any) -> _Chunk:  #429 (line in Coconut source)
    kept = [chunk[i:i + 1] for i, keep in enumerate(keeps) if keep]  #430 (line in Coconut source)
    # (the empty slice gives an empty chunk of the same type)
    if (_coconut.isinstance)(chunk, (list, tuple)):  #434 (line in Coconut source)
        return reduce((_coconut.operator.add), kept, chunk[:0])  #433 (line in Coconut source)
    return _coconut_tail_call_of(chunk[:0].join)(kept)  #435 (line in Coconut source)


# Conduits that take some of the inputs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept)  #429 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def take(n: int) -> Conduit[T.Any, T.Any]:  #442 (line in Coconut source)
    """
    take :: Monad m => Int -> ConduitT a a m ()
    -- passes on n inputs at most. If downstream finishes first, the rest of
    --  them aren't read; see takeExactly.
    """  #447 (line in Coconut source)
    if n > 0:  #448 (line in Coconut source)
        return _coconut_tail_call_of(_on_input)(lambda x: _then(_Yield(x), lambda: take(n - 1)))  #448 (line in Coconut source)
    return _done  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #442 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def takeE(n: int) -> Conduit[_Chunk, _Chunk]:  #451 (line in Coconut source)
    """
    takeE :: (Monad m, IsSequence seq) => Index seq -> ConduitT seq seq m ()
    -- chunks with n elements in all, at most
    """  #455 (line in Coconut source)
    if n > 0:  #458 (line in Coconut source)
        return _coconut_tail_call_of(_on_input)(lambda x: (  #456 (line in Coconut source)
            _then(_yield_chunk(x[:n]), lambda: _then(_leave(x[n:]), lambda: takeE(n - len(x))))))  #457 (line in Coconut source)
    return _done  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeE)  #451 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #461 (line in Coconut source)

@_coconut_tco  #464 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_9], bool]) -> Conduit[_coconut_typevar_A_9, _coconut_typevar_A_9]:  #461 (line in Coconut source)
    """
    takeWhile :: Monad m => (a -> Bool) -> ConduitT a a m ()
    """  #464 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: _then(_Yield(x), lambda: takeWhile(pred)) if pred(x) else leftover(x))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #461 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def takeWhileE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Conduit[_Chunk, _Chunk]:  #468 (line in Coconut source)
    """
    takeWhileE :: (Monad m, IsSequence seq) => (Element seq -> Bool) -> ConduitT seq seq m ()
    """  #471 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    def _coconut_where_go_on_0(x):  #473 (line in Coconut source)
        n = _run_length(pred, x)  #474 (line in Coconut source)
        return _coconut_tail_call_of(_then)(  #475 (line in Coconut source)
            _yield_chunk(x[:n]),  #476 (line in Coconut source)
            lambda: leftover(x[n:]) if n < len(x) else takeWhileE(pred))  #477 (line in Coconut source)



    return _coconut_tail_call_of(_on_input)(_coconut_where_go_on_0)  #472 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileE)  #468 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def _exactly(taken: _C, inner: _C) -> _C:  #481 (line in Coconut source)
    """inner on what taken passes on, all of which is read even if inner finishes first."""  #482 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(taken, _Under(inner, _Then(lambda result: _then(sinkNull, lambda: _Return(result)))))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #481 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #486 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #486 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #486 (line in Coconut source)

@_coconut_tco  #491 (line in Coconut source)
def takeExactly(n: int, inner: ConduitT[_coconut_typevar_A_10, _coconut_typevar_B_3, _coconut_typevar_R_0]) -> ConduitT[_coconut_typevar_A_10, _coconut_typevar_B_3, _coconut_typevar_R_0]:  #486 (line in Coconut source)
    """
    takeExactly :: Monad m => Int -> ConduitT a b m r -> ConduitT a b m r
    -- runs inner on the next n inputs, all of which are read, even if inner
    --  finishes before the last one
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(_exactly)(take(n), inner)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExactly)  #486 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #495 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #495 (line in Coconut source)

@_coconut_tco  #498 (line in Coconut source)
def takeExactlyE(n: int, inner: ConduitT[_Chunk, _coconut_typevar_B_4, _coconut_typevar_R_1]) -> ConduitT[_Chunk, _coconut_typevar_B_4, _coconut_typevar_R_1]:  #495 (line in Coconut source)
    """
    takeExactlyE :: (Monad m, IsSequence a) => Index a -> ConduitT a b m r -> ConduitT a b m r
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(_exactly)(takeE(n), inner)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExactlyE)  #495 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #502 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #502 (line in Coconut source)

@_coconut_tco  #510 (line in Coconut source)
def takeExactlyUntilE(  #502 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #503 (line in Coconut source)
    inner: ConduitT[_Chunk, _coconut_typevar_B_5, _coconut_typevar_R_2]  #504 (line in Coconut source)
    ) -> ConduitT[_Chunk, _coconut_typevar_B_5, _coconut_typevar_R_2]:  #505 (line in Coconut source)
    """
    takeExactlyUntilE :: (Monad m, IsSequence seq) => (Element seq -> Bool) -> ConduitT seq o m r -> ConduitT seq o m r
    -- runs inner on everything before the first element that pred holds for,
    --  which is read, but isn't given to inner
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(_exactly)(_until(pred), inner)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExactlyUntilE)  #502 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def _until(pred: _coconut.typing.Callable[[T.Any], bool]) -> Conduit[_Chunk, _Chunk]:  #514 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    def _coconut_where_go_on_1(x):  #516 (line in Coconut source)
        n = _run_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), x)  #517 (line in Coconut source)
        return _coconut_tail_call_of(_then)(  #518 (line in Coconut source)
            _yield_chunk(x[:n]),  #519 (line in Coconut source)
            lambda: _leave(x[n + 1:]) if n < len(x) else _until(pred))  #520 (line in Coconut source)



    return _coconut_tail_call_of(_on_input)(_coconut_where_go_on_1)  #515 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until)  #514 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #524 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #524 (line in Coconut source)

@_coconut_tco  #528 (line in Coconut source)
def line(inner: ConduitT[str, _coconut_typevar_B_6, _coconut_typevar_R_3]) -> ConduitT[str, _coconut_typevar_B_6, _coconut_typevar_R_3]:  #524 (line in Coconut source)
    """
    line :: (Monad m, IsSequence seq, Element seq ~ Char) => ConduitT seq o m r -> ConduitT seq o m r
    -- runs inner on the rest of a line (without the newline), all of which is read
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(takeExactlyUntilE)((_coconut_complex_partial(_coconut.operator.eq, {1: "\n"}, 2, ())), inner)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line)  #524 (line in Coconut source)


_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #532 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #532 (line in Coconut source)

@_coconut_tco  #535 (line in Coconut source)
def lineAscii(inner: ConduitT[bytes, _coconut_typevar_B_7, _coconut_typevar_R_4]) -> ConduitT[bytes, _coconut_typevar_B_7, _coconut_typevar_R_4]:  #532 (line in Coconut source)
    """
    lineAscii :: (Monad m, IsSequence seq, Element seq ~ Word8) => ConduitT seq o m r -> ConduitT seq o m r
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(takeExactlyUntilE)((_coconut_complex_partial(_coconut.operator.eq, {1: 10}, 2, ())), inner)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineAscii)  #532 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #539 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #539 (line in Coconut source)

@_coconut_tco  #543 (line in Coconut source)
def mapWhile(func: _coconut.typing.Callable[[_coconut_typevar_A_11], Maybe[_coconut_typevar_B_8]]) -> Conduit[_coconut_typevar_A_11, _coconut_typevar_B_8]:  #539 (line in Coconut source)
    """
    mapWhile :: Monad m => (a -> Maybe b) -> ConduitT a b m ()
    -- until func gives Nothing for an input, which is put back
    """  #543 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    def _coconut_where_go_on_2(x: T.Any) -> _C:  #545 (line in Coconut source)
        _coconut_case_match_to_0 = func(x)  #546 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #547 (line in Coconut source)
        if TYPE_CHECKING:  #547 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #547 (line in Coconut source)
            y = _coconut.unmatched  #547 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #547 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #547 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #547 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_10[0]  #547 (line in Coconut source)
                _coconut_case_match_check_0 = True  #547 (line in Coconut source)
        if _coconut_case_match_check_0:  #547 (line in Coconut source)
            y = _coconut_match_set_name_y  #547 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #547 (line in Coconut source)
            return _coconut_tail_call_of(_then)(_Yield(y), lambda: mapWhile(func))  #548 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #549 (line in Coconut source)
            return _coconut_tail_call_of(leftover)(x)  #550 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_on_2, None, lambda: {"T": lambda: T, "_C": lambda: _C})  #545 (line in Coconut source)


    return _coconut_tail_call_of(_on_input)(_coconut_where_go_on_2)  #544 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWhile)  #539 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #553 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #553 (line in Coconut source)

@_coconut_tco  #557 (line in Coconut source)
def peekForever(inner: ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, Unit]) -> Conduit[_coconut_typevar_I_0, _coconut_typevar_O_0]:  #553 (line in Coconut source)
    """
    peekForever :: Monad m => ConduitT i o m () -> ConduitT i o m ()
    -- runs inner again and again until the input ends
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(  #558 (line in Coconut source)
        lambda x: _then(  #559 (line in Coconut source)
            leftover(x), lambda: _then(inner, lambda: peekForever(inner))))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekForever)  #553 (line in Coconut source)


_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #565 (line in Coconut source)

@_coconut_tco  #569 (line in Coconut source)
def peekForeverE(inner: ConduitT[_Chunk, _coconut_typevar_O_1, Unit]) -> Conduit[_Chunk, _coconut_typevar_O_1]:  #565 (line in Coconut source)
    """
    peekForeverE :: (Monad m, MonoFoldable i) => ConduitT i o m () -> ConduitT i o m ()
    -- peekForever, but ignores empty chunks
    """  #569 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: (  #570 (line in Coconut source)
        _then(leftover(x), lambda: _then(inner, lambda: peekForeverE(inner)))  #571 (line in Coconut source)
        if x  #572 (line in Coconut source)
        else peekForeverE(inner)))  #573 (line in Coconut source)


# Conduits with a state:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekForeverE)  #565 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #580 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #580 (line in Coconut source)

@_coconut_tco  #583 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_B_9], _coconut_typevar_A_12], acc: _coconut_typevar_A_12) -> Conduit[_coconut_typevar_B_9, _coconut_typevar_A_12]:  #580 (line in Coconut source)
    """
    scanl :: Monad m => (a -> b -> a) -> a -> ConduitT b a m ()
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_Yield(acc), lambda: _on_input(lambda x: scanl(func, func(acc, x))))  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #580 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def scanlM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any) -> Conduit[T.Any, T.Any]:  #587 (line in Coconut source)
    """
    scanlM :: Monad m => (a -> b -> m a) -> a -> ConduitT b a m ()
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_Yield(acc), lambda: _on_input(lambda x: _run(func(acc, x), _coconut_partial(scanlM, func))))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanlM)  #587 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def mapAccumWhile(  #594 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #595 (line in Coconut source)
    state: T.Any  #596 (line in Coconut source)
    ) -> ConduitT[T.Any, T.Any, T.Any]:  #597 (line in Coconut source)
    """
    mapAccumWhile :: Monad m => (a -> s -> Either s (s, b)) -> s -> ConduitT a b m s
    -- func(x, state) gives Right((new state, output)), or Left(the last state)
    """  #601 (line in Coconut source)
    return _coconut_tail_call_of(mapAccumWhileM)(lambda x, s: pure(func(x, s)), state)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWhile)  #594 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def mapAccumWhileM(  #605 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #606 (line in Coconut source)
    state: T.Any  #607 (line in Coconut source)
    ) -> ConduitT[T.Any, T.Any, T.Any]:  #608 (line in Coconut source)
    """
    mapAccumWhileM :: Monad m => (a -> s -> m (Either s (s, b))) -> s -> ConduitT a b m s
    """  #611 (line in Coconut source)
    if TYPE_CHECKING:  #613 (line in Coconut source)
        @_coconut_tco  #613 (line in Coconut source)
        def _coconut_where_on_input_1(x: Maybe[T.Any]) -> _C:  #613 (line in Coconut source)

            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #615 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #615 (line in Coconut source)
                _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #615 (line in Coconut source)
                return _run(func(_coconut_case_x_1, state), _coconut_where_go_on_3)  #615 (line in Coconut source)
            return _Return(state)  #616 (line in Coconut source)

    else:  #613 (line in Coconut source)
        @_coconut_tco  #613 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #613 (line in Coconut source)
        def _coconut_where_on_input_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #613 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #613 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #613 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #613 (line in Coconut source)
            if not _coconut_match_check_4:  #615 (line in Coconut source)
                if _coconut_match_args_len == 1:  #615 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #615 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #615 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #615 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #615 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_12[0]  #615 (line in Coconut source)
                            if not _coconut_match_kwargs:  #615 (line in Coconut source)
                                _coconut_match_check_4 = True  #615 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #615 (line in Coconut source)
                            _coconut_match_check_4 = None  #615 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_11, Just, 'Just', 1, ())  #615 (line in Coconut source)
                if _coconut_match_check_4:  #615 (line in Coconut source)
                    x = _coconut_match_set_name_x  #615 (line in Coconut source)

                    return _coconut_tail_call_of(_run)(func(x, state), _coconut_where_go_on_3)  #615 (line in Coconut source)

            if not _coconut_match_check_4:  #616 (line in Coconut source)
                if _coconut_match_args_len == 1:  #616 (line in Coconut source)
                    if not _coconut_match_kwargs:  #616 (line in Coconut source)
                        _coconut_match_check_4 = True  #616 (line in Coconut source)
                if _coconut_match_check_4:  #616 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(state)  #616 (line in Coconut source)


            if not _coconut_match_check_4:  #613 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #613 (line in Coconut source)




    if TYPE_CHECKING:  #618 (line in Coconut source)
        @_coconut_tco  #618 (line in Coconut source)
        def _coconut_where_go_on_3(result: Either[T.Any, T.Any]) -> _C:  #618 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #618 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #618 (line in Coconut source)
                    pass  #618 (line in Coconut source)
                elif _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #618 (line in Coconut source)
                    _coconut.match_unhandled(result)  #618 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #618 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #618 (line in Coconut source)
                        pass  #618 (line in Coconut source)
                    else:  #618 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #618 (line in Coconut source)
                else:  #618 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #618 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #620 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #623 (line in Coconut source)
            if _coconut.isinstance(result, Right) and _coconut.bool():  #620 (line in Coconut source)
                _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #620 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #620 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_2) == 2  #620 (line in Coconut source)
                new_state = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #620 (line in Coconut source)
                y = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #620 (line in Coconut source)
                return _then(  #620 (line in Coconut source)
                    _Yield(y), lambda: mapAccumWhileM(func, new_state))  #621 (line in Coconut source)
            if _coconut.isinstance(result, Left):  #623 (line in Coconut source)
                last_state = _coconut_sentinel  #623 (line in Coconut source)
                return _Return(last_state)  #623 (line in Coconut source)


            raise _coconut.NotImplementedError  #618 (line in Coconut source)
    else:  #618 (line in Coconut source)
        @_coconut_tco  #618 (line in Coconut source)
        @_coconut_match_params('1 result', {"result": 'Either[T.Any, T.Any]', "return": '_C'}, closure={"Either": lambda: Either, "T": lambda: T, "_C": lambda: _C})  #618 (line in Coconut source)
        def _coconut_where_go_on_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #618 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #618 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #618 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #618 (line in Coconut source)
            if not _coconut_match_check_5:  #620 (line in Coconut source)
                if _coconut_match_args_len == 1:  #620 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #620 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #620 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Right, 'Right', 1)  # type: _coconut_matched_fields  #620 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #620 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #620 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2):  #620 (line in Coconut source)
                                _coconut_match_set_name_new_state = _coconut_match_temp_15[0]  #620 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_15[1]  #620 (line in Coconut source)
                                if not _coconut_match_kwargs:  #620 (line in Coconut source)
                                    _coconut_match_check_5 = True  #620 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #620 (line in Coconut source)
                            _coconut_match_check_5 = None  #620 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_13, Right, 'Right', 1, ())  #620 (line in Coconut source)
                if _coconut_match_check_5:  #620 (line in Coconut source)
                    new_state = _coconut_match_set_name_new_state  #620 (line in Coconut source)
                    y = _coconut_match_set_name_y  #620 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #620 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((new_state, y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #620 (line in Coconut source)

                    return _coconut_tail_call_of(_then)(  #620 (line in Coconut source)
                        _Yield(y), lambda: mapAccumWhileM(func, new_state))  #621 (line in Coconut source)

            if not _coconut_match_check_5:  #623 (line in Coconut source)
                if _coconut_match_args_len == 1:  #623 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #623 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #623 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #623 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #623 (line in Coconut source)
                            _coconut_match_set_name_last_state = _coconut_match_temp_17[0]  #623 (line in Coconut source)
                            if not _coconut_match_kwargs:  #623 (line in Coconut source)
                                _coconut_match_check_5 = True  #623 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #623 (line in Coconut source)
                            _coconut_match_check_5 = None  #623 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_16, Left, 'Left', 1, ())  #623 (line in Coconut source)
                if _coconut_match_check_5:  #623 (line in Coconut source)
                    last_state = _coconut_match_set_name_last_state  #623 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(last_state)  #623 (line in Coconut source)



            if not _coconut_match_check_5:  #618 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #618 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_1)  #612 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWhileM)  #605 (line in Coconut source)


@_coconut_tco  #626 (line in Coconut source)
def concatMapAccum(  #626 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #627 (line in Coconut source)
    state: T.Any  #628 (line in Coconut source)
    ) -> Conduit[T.Any, T.Any]:  #629 (line in Coconut source)
    """
    concatMapAccum :: Monad m => (a -> accum -> (accum, [b])) -> accum -> ConduitT a b m ()
    """  #632 (line in Coconut source)
    return _coconut_tail_call_of(concatMapAccumM)(lambda x, s: pure(func(x, s)), state)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapAccum)  #626 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def concatMapAccumM(  #636 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #637 (line in Coconut source)
    state: T.Any  #638 (line in Coconut source)
    ) -> Conduit[T.Any, T.Any]:  #639 (line in Coconut source)
    """
    concatMapAccumM :: Monad m => (a -> accum -> m (accum, [b])) -> accum -> ConduitT a b m ()
    """  #642 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #643 (line in Coconut source)
        if TYPE_CHECKING:  #643 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #643 (line in Coconut source)
        else:  #643 (line in Coconut source)
            try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #643 (line in Coconut source)
            except _coconut.NameError: pass  #643 (line in Coconut source)
        if TYPE_CHECKING:  #643 (line in Coconut source)
            _coconut_lambda_0 = (  #644 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #643 (line in Coconut source)
                _then(yieldMany(ys), lambda: concatMapAccumM(func, new_state)))) for  #644 (line in Coconut source)
                [new_state, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #643 (line in Coconut source)
        else:  #643 (line in Coconut source)
            @_coconut_tco  #643 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #643 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #643 (line in Coconut source)
                if TYPE_CHECKING:  #643 (line in Coconut source)
                    _coconut_match_set_name_new_state = _coconut.unmatched  #643 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut.unmatched  #643 (line in Coconut source)
                    new_state = _coconut.unmatched  #643 (line in Coconut source)
                    ys = _coconut.unmatched  #643 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #644 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #643 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #643 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((new_state, ys))', _coconut_match_args, _coconut_match_kwargs)  #643 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #643 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2)):  #643 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((new_state, ys))', _coconut_match_args, _coconut_match_kwargs)  #643 (line in Coconut source)
                _coconut_match_set_name_new_state = _coconut_match_temp_18[0]  #643 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_18[1]  #643 (line in Coconut source)
                if _coconut_match_kwargs:  #643 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((new_state, ys))', _coconut_match_args, _coconut_match_kwargs)  #643 (line in Coconut source)
                new_state = _coconut_match_set_name_new_state  #643 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #643 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #643 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((new_state, ys))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #643 (line in Coconut source)
                return _coconut_tail_call_of(_then)(yieldMany(ys), lambda: concatMapAccumM(func, new_state))  #644 (line in Coconut source)

        return _coconut_lambda_0  #643 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: _run(func(x, state), ((lambda _coconut_lambda_arg_0: ([((  #643 (line in Coconut source)
        _then(yieldMany(ys), lambda: concatMapAccumM(func, new_state)))) for  #644 (line in Coconut source)
        [new_state, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapAccumM)  #636 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #648 (line in Coconut source)

@_coconut_tco  #651 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_13) -> Conduit[_coconut_typevar_A_13, _coconut_typevar_A_13]:  #648 (line in Coconut source)
    """
    intersperse :: Monad m => a -> ConduitT a a m ()
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(  #652 (line in Coconut source)
        lambda x: _then(  #653 (line in Coconut source)
            _Yield(x), lambda: concatMap(lambda y: [sep, y])))  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #648 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def slidingWindow(size: int) -> Conduit[T.Any, T.List[T.Any]]:  #659 (line in Coconut source)
    """
    slidingWindow :: (Monad m, IsSequence seq, Element seq ~ a) => Int -> ConduitT a seq m ()
    -- each size inputs in a row: slidingWindow(2) makes 1, 2, 3 into [1, 2],
    --  [2, 3]. If there aren't that many, it yields what there is.
    """  #664 (line in Coconut source)
    return _coconut_tail_call_of(_filling_window)(max(size, 1), [])  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindow)  #659 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def _filling_window(missing: int, window: T.List[T.Any]) -> _C:  #668 (line in Coconut source)
    if missing == 0:  #669 (line in Coconut source)
        return _coconut_tail_call_of(_then)(  #670 (line in Coconut source)
            _Yield(window), lambda: _on_input(lambda x: _filling_window(0, window[1:] + [x,])))  #671 (line in Coconut source)
    if TYPE_CHECKING:  #674 (line in Coconut source)
        @_coconut_tco  #674 (line in Coconut source)
        def _coconut_where_on_input_2(x: Maybe[T.Any]) -> _C:  #674 (line in Coconut source)

            _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #676 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #676 (line in Coconut source)
                _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #676 (line in Coconut source)
                return _filling_window(missing - 1, window + [_coconut_case_x_2,])  #676 (line in Coconut source)
            return _Yield(window)  #677 (line in Coconut source)


    # Conduits that divide the input up differently:


    else:  #674 (line in Coconut source)
        @_coconut_tco  #674 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #674 (line in Coconut source)
        def _coconut_where_on_input_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #674 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #674 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #674 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #674 (line in Coconut source)
            if not _coconut_match_check_6:  #676 (line in Coconut source)
                if _coconut_match_args_len == 1:  #676 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #676 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #676 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  # type: _coconut_matched_fields  #676 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #676 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #676 (line in Coconut source)
                            if not _coconut_match_kwargs:  #676 (line in Coconut source)
                                _coconut_match_check_6 = True  #676 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #676 (line in Coconut source)
                            _coconut_match_check_6 = None  #676 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_19, Just, 'Just', 1, ())  #676 (line in Coconut source)
                if _coconut_match_check_6:  #676 (line in Coconut source)
                    x = _coconut_match_set_name_x  #676 (line in Coconut source)

                    return _coconut_tail_call_of(_filling_window)(missing - 1, window + [x,])  #676 (line in Coconut source)

            if not _coconut_match_check_6:  #677 (line in Coconut source)
                if _coconut_match_args_len == 1:  #677 (line in Coconut source)
                    if not _coconut_match_kwargs:  #677 (line in Coconut source)
                        _coconut_match_check_6 = True  #677 (line in Coconut source)
                if _coconut_match_check_6:  #677 (line in Coconut source)

                    return _coconut_tail_call_of(_Yield)(window)  #677 (line in Coconut source)






            if not _coconut_match_check_6:  #674 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_3)  #674 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_2)  #673 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filling_window)  #668 (line in Coconut source)


@_coconut_tco  #683 (line in Coconut source)
def conduitVector(size: int) -> Conduit[T.Any, (...)]:  #683 (line in Coconut source)
    """
    conduitVector :: (Vector v a, PrimMonad m) => Int -> ConduitT a (v a) m ()
    -- vectors (which are tuples) of size inputs, and then one of what's left
    """  #687 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(  #688 (line in Coconut source)
        sinkVectorN(size),  #689 (line in Coconut source)
        _Then(lambda v: _then(_Yield(v), lambda: conduitVector(size)) if v else _done))  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conduitVector)  #683 (line in Coconut source)


@_coconut_tco  #694 (line in Coconut source)
def chunksOfE(size: int) -> Conduit[_Chunk, _Chunk]:  #694 (line in Coconut source)
    """
    chunksOfE :: (Monad m, IsSequence seq) => Index seq -> ConduitT seq seq m ()
    -- chunks of size elements, and then one of what's left
    """  #698 (line in Coconut source)
    return _coconut_tail_call_of(_then)(chunksOfExactlyE(size), lambda: _on_input(_Yield))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOfE)  #694 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def chunksOfExactlyE(size: int) -> Conduit[_Chunk, _Chunk]:  #702 (line in Coconut source)
    """
    chunksOfExactlyE :: (Monad m, IsSequence seq) => Index seq -> ConduitT seq seq m ()
    -- chunks of size elements. If there are fewer than that at the end,
    --  they're put back.
    """  #707 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: _chunking(size, x) if x else chunksOfExactlyE(size))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOfExactlyE)  #702 (line in Coconut source)


@_coconut_tco  #711 (line in Coconut source)
def _chunking(size: int, x: _Chunk) -> _C:  #711 (line in Coconut source)
    if len(x) >= size:  #712 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_Yield(x[:size]), lambda: _chunking(size, x[size:]))  #713 (line in Coconut source)
    if not x:  #714 (line in Coconut source)
        return _coconut_tail_call_of(chunksOfExactlyE)(size)  #715 (line in Coconut source)
    return _coconut_tail_call_of(_collecting)(size, len(x), (x, ()))  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunking)  #711 (line in Coconut source)


@_coconut_tco  #719 (line in Coconut source)
def _collecting(size: int, found: int, pieces: T.Any) -> _C:  #719 (line in Coconut source)
    if TYPE_CHECKING:  #721 (line in Coconut source)
        @_coconut_tco  #721 (line in Coconut source)
        def _coconut_where_on_input_3(x: Maybe[T.Any]) -> _C:  #721 (line in Coconut source)

            _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #723 (line in Coconut source)
            _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #726 (line in Coconut source)
            _coconut_case_item_3 = x  #723 (line in Coconut source)
            if _coconut.bool():  #723 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, Just)  #723 (line in Coconut source)
                _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_3))[0]  #723 (line in Coconut source)
                if found + len(_coconut_case_x_3) < size:  #723 (line in Coconut source)
                    return _collecting(  #723 (line in Coconut source)
                        size, found + len(_coconut_case_x_3), (_coconut_case_x_3, pieces))  #724 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #726 (line in Coconut source)
                _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #726 (line in Coconut source)
                return _chunking(size, _joined((_coconut_case_x_4, pieces)))  #726 (line in Coconut source)
            return leftover(_joined(pieces))  #727 (line in Coconut source)


    else:  #721 (line in Coconut source)
        @_coconut_tco  #721 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #721 (line in Coconut source)
        def _coconut_where_on_input_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #721 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #721 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #721 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #721 (line in Coconut source)
            if not TYPE_CHECKING:  #721 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_sentinel  #721 (line in Coconut source)
            if not _coconut_match_check_7:  #723 (line in Coconut source)
                if _coconut_match_args_len == 1:  #723 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #723 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #723 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_22, Just, 'Just', 1)  # type: _coconut_matched_fields  #723 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #723 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_21[0]  #723 (line in Coconut source)
                            if not _coconut_match_kwargs:  #723 (line in Coconut source)
                                _coconut_match_check_7 = True  #723 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #723 (line in Coconut source)
                            _coconut_match_check_7 = None  #723 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_22, Just, 'Just', 1, ())  #723 (line in Coconut source)
                if _coconut_match_check_7:  #723 (line in Coconut source)
                    x = _coconut_match_set_name_x  #723 (line in Coconut source)
                    if found + len(x) < size:  #723 (line in Coconut source)

                        return _coconut_tail_call_of(_collecting)(  #723 (line in Coconut source)
                            size, found + len(x), (x, pieces))  #724 (line in Coconut source)
                    else:  #723 (line in Coconut source)
                        _coconut_match_check_7 = False  #723 (line in Coconut source)

            if not _coconut_match_check_7:  #726 (line in Coconut source)
                if _coconut_match_args_len == 1:  #726 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #726 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_21 is _coconut_match_temp_23 or _coconut.isinstance(_coconut_match_temp_23, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #726 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_21 is not _coconut_match_temp_23 else _coconut_match_temp_23  # type: _coconut_matched_fields  #726 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #726 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #726 (line in Coconut source)
                            if not _coconut_match_kwargs:  #726 (line in Coconut source)
                                _coconut_match_check_7 = True  #726 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #726 (line in Coconut source)
                            _coconut_match_check_7 = None  #726 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_23, Just, 'Just', 1, ())  #726 (line in Coconut source)
                if _coconut_match_check_7:  #726 (line in Coconut source)
                    x = _coconut_match_set_name_x  #726 (line in Coconut source)

                    return _coconut_tail_call_of(_chunking)(size, _joined((x, pieces)))  #726 (line in Coconut source)

            if not _coconut_match_check_7:  #727 (line in Coconut source)
                if _coconut_match_args_len == 1:  #727 (line in Coconut source)
                    if not _coconut_match_kwargs:  #727 (line in Coconut source)
                        _coconut_match_check_7 = True  #727 (line in Coconut source)
                if _coconut_match_check_7:  #727 (line in Coconut source)

                    return _coconut_tail_call_of(leftover)(_joined(pieces))  #727 (line in Coconut source)



            if not _coconut_match_check_7:  #721 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_4)  #721 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_3)  #720 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collecting)  #719 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def _joined(pieces: T.Any) -> _Chunk:  #730 (line in Coconut source)
    """The chunks in a linked list, with the last one first, as one chunk."""  #731 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)(list(reversed(_cells(pieces))))  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #730 (line in Coconut source)


@_coconut_tco  #735 (line in Coconut source)
def splitOnUnboundedE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Conduit[_Chunk, _Chunk]:  #735 (line in Coconut source)
    """
    splitOnUnboundedE :: (Monad m, IsSequence seq) => (Element seq -> Bool) -> ConduitT seq seq m ()
    -- what's between the elements that pred holds for, however long that is
    --  (so don't use it on input that you don't trust)
    """  #740 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(_coconut_partial(_splitting, pred, ()))  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOnUnboundedE)  #735 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def _splitting(pred: _coconut.typing.Callable[[T.Any], bool], pieces: T.Any, x: _Chunk) -> _C:  #744 (line in Coconut source)
    n = _run_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), x)  #745 (line in Coconut source)
    if n < len(x):  #746 (line in Coconut source)
        return _coconut_tail_call_of(_then)(  #747 (line in Coconut source)
            _Yield(_joined((x[:n], pieces))), lambda: _splitting(pred, (), x[n + 1:]))  #748 (line in Coconut source)
    if TYPE_CHECKING:  #751 (line in Coconut source)
        @_coconut_tco  #751 (line in Coconut source)
        def _coconut_where_on_input_4(more: Maybe[T.Any]) -> _C:  #751 (line in Coconut source)

            _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #753 (line in Coconut source)
            if _coconut.isinstance(more, Just):  #753 (line in Coconut source)
                _coconut_case_more_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(more))[0]  #753 (line in Coconut source)
                return _splitting(pred, (x, pieces), _coconut_case_more_0)  #753 (line in Coconut source)
            return _yield_chunk(_joined((x, pieces)))  #754 (line in Coconut source)


    #: linesUnbounded :: (Monad m, IsSequence seq, Element seq ~ Char) => ConduitT seq seq m ()
    #: -- the lines of some text, without their newlines
    else:  #751 (line in Coconut source)
        @_coconut_tco  #751 (line in Coconut source)
        @_coconut_match_params('1 more', {"more": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #751 (line in Coconut source)
        def _coconut_where_on_input_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #751 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #751 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #751 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #751 (line in Coconut source)
            if not _coconut_match_check_8:  #753 (line in Coconut source)
                if _coconut_match_args_len == 1:  #753 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #753 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #753 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1)  # type: _coconut_matched_fields  #753 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #753 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_26[0]  #753 (line in Coconut source)
                            if not _coconut_match_kwargs:  #753 (line in Coconut source)
                                _coconut_match_check_8 = True  #753 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #753 (line in Coconut source)
                            _coconut_match_check_8 = None  #753 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_25, Just, 'Just', 1, ())  #753 (line in Coconut source)
                if _coconut_match_check_8:  #753 (line in Coconut source)
                    more = _coconut_match_set_name_more  #753 (line in Coconut source)

                    return _coconut_tail_call_of(_splitting)(pred, (x, pieces), more)  #753 (line in Coconut source)

            if not _coconut_match_check_8:  #754 (line in Coconut source)
                if _coconut_match_args_len == 1:  #754 (line in Coconut source)
                    if not _coconut_match_kwargs:  #754 (line in Coconut source)
                        _coconut_match_check_8 = True  #754 (line in Coconut source)
                if _coconut_match_check_8:  #754 (line in Coconut source)

                    return _coconut_tail_call_of(_yield_chunk)(_joined((x, pieces)))  #754 (line in Coconut source)





            if not _coconut_match_check_8:  #751 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_5)  #751 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_4)  #750 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_splitting)  #744 (line in Coconut source)


linesUnbounded: Conduit[str, str] = splitOnUnboundedE((_coconut_complex_partial(_coconut.operator.eq, {1: "\n"}, 2, ())))  #759 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #759 (line in Coconut source)

#: linesUnboundedAscii :: (Monad m, IsSequence seq, Element seq ~ Word8) => ConduitT seq seq m ()
linesUnboundedAscii: Conduit[bytes, bytes] = splitOnUnboundedE((_coconut_complex_partial(_coconut.operator.eq, {1: 10}, 2, ())))  #762 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #762 (line in Coconut source)

#: unlines :: (Monad m, IsSequence seq, Element seq ~ Char) => ConduitT seq seq m ()
#: -- adds a newline to the end of each input
unlines: Conduit[str, str] = map((_coconut_complex_partial(_coconut.operator.add, {1: "\n"}, 2, ())))  #766 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #766 (line in Coconut source)

#: unlinesAscii :: (Monad m, IsSequence seq, Element seq ~ Word8) => ConduitT seq seq m ()
unlinesAscii: Conduit[bytes, bytes] = map((_coconut_complex_partial(_coconut.operator.add, {1: b"\n"}, 2, ())))  #769 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #769 (line in Coconut source)


# Text and builders:


#: encodeUtf8 :: (Monad m, Utf8 text binary) => ConduitT text binary m ()
encodeUtf8: Conduit[str, bytes] = map(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")))  #776 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #776 (line in Coconut source)


@_coconut_tco  #779 (line in Coconut source)
def _decoding(decode: _coconut.typing.Callable[[bytes], Some]) -> Conduit[bytes, str]:  #779 (line in Coconut source)
    if TYPE_CHECKING:  #781 (line in Coconut source)
        @_coconut_tco  #781 (line in Coconut source)
        def _coconut_where_on_input_5(x: Maybe[T.Any]) -> _C:  #781 (line in Coconut source)

            _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #783 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #783 (line in Coconut source)
                bs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #783 (line in Coconut source)
                @_coconut_tco  #783 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #783 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #783 (line in Coconut source)
                    if TYPE_CHECKING:  #783 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut.unmatched  #783 (line in Coconut source)
                        _coconut_match_set_name_go_on = _coconut.unmatched  #783 (line in Coconut source)
                        t = _coconut.unmatched  #784 (line in Coconut source)
                        go_on = _coconut.unmatched  #784 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #783 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #783 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #783 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (Some(t, _, go_on))', _coconut_match_args, _coconut_match_kwargs)  #783 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #783 (line in Coconut source)
                    if not (  #783 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_27, Some if TYPE_CHECKING or _coconut_type(Some) is _coconut_type else _coconut_checkable(Some))):  #784 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (Some(t, _, go_on))', _coconut_match_args, _coconut_match_kwargs)  #783 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Some, 'Some', 3)  # type: _coconut_matched_fields  #783 (line in Coconut source)
                    if _coconut_match_temp_28 is None:  #783 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (Some(t, _, go_on))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_27, Some, 'Some', 3, ()))  #783 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_28[0]  #783 (line in Coconut source)
                    _coconut_match_set_name_go_on = _coconut_match_temp_28[2]  #783 (line in Coconut source)
                    if _coconut_match_kwargs:  #783 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (Some(t, _, go_on))', _coconut_match_args, _coconut_match_kwargs)  #783 (line in Coconut source)
                    t = _coconut_match_set_name_t  #783 (line in Coconut source)
                    go_on = _coconut_match_set_name_go_on  #783 (line in Coconut source)
                    return _coconut_tail_call_of(_then)(_yield_chunk(t), lambda: _decoding(go_on))  #784 (line in Coconut source)

                return ((_coconut_lambda_1))(decode(bs))  #783 (line in Coconut source)
            @_coconut_tco  #786 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #786 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #786 (line in Coconut source)
                if TYPE_CHECKING:  #786 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut.unmatched  #786 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #786 (line in Coconut source)
                    t = _coconut.unmatched  #786 (line in Coconut source)
                    rest = _coconut.unmatched  #786 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #786 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #786 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #786 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (Some(t, rest, _))', _coconut_match_args, _coconut_match_kwargs)  #786 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #786 (line in Coconut source)
                if not (  #786 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_29, Some if TYPE_CHECKING or _coconut_type(Some) is _coconut_type else _coconut_checkable(Some))):  #787 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (Some(t, rest, _))', _coconut_match_args, _coconut_match_kwargs)  #786 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Some, 'Some', 3)  # type: _coconut_matched_fields  #786 (line in Coconut source)
                if _coconut_match_temp_30 is None:  #786 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (Some(t, rest, _))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_29, Some, 'Some', 3, ()))  #786 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_30[0]  #786 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_30[1]  #786 (line in Coconut source)
                if _coconut_match_kwargs:  #786 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (Some(t, rest, _))', _coconut_match_args, _coconut_match_kwargs)  #786 (line in Coconut source)
                t = _coconut_match_set_name_t  #786 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #786 (line in Coconut source)
                return _coconut_tail_call_of(_then)(  #787 (line in Coconut source)
                        _yield_chunk(t), lambda: _yield_chunk("\ufffd" * len(rest)))  #788 (line in Coconut source)

            return ((_coconut_lambda_2))(decode(b""))  #786 (line in Coconut source)


    #: decodeUtf8 :: MonadThrow m => ConduitT ByteString Text m ()
    #: -- a character can be divided between chunks; invalid bytes raise an exception
    else:  #781 (line in Coconut source)
        @_coconut_tco  #781 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #781 (line in Coconut source)
        def _coconut_where_on_input_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #781 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #781 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #781 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #781 (line in Coconut source)
            if not _coconut_match_check_9:  #783 (line in Coconut source)
                if _coconut_match_args_len == 1:  #783 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #783 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #783 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #783 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #783 (line in Coconut source)
                            _coconut_match_set_name_bs = _coconut_match_temp_32[0]  #783 (line in Coconut source)
                            if not _coconut_match_kwargs:  #783 (line in Coconut source)
                                _coconut_match_check_9 = True  #783 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #783 (line in Coconut source)
                            _coconut_match_check_9 = None  #783 (line in Coconut source)
                            _coconut_match_left_out_6 = (_coconut_match_temp_31, Just, 'Just', 1, ())  #783 (line in Coconut source)
                if _coconut_match_check_9:  #783 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #783 (line in Coconut source)

                    @_coconut_tco  #783 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #783 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #783 (line in Coconut source)
                        if TYPE_CHECKING:  #783 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut.unmatched  #783 (line in Coconut source)
                            _coconut_match_set_name_go_on = _coconut.unmatched  #783 (line in Coconut source)
                            t = _coconut.unmatched  #784 (line in Coconut source)
                            go_on = _coconut.unmatched  #784 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #783 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #783 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #783 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (Some(t, _, go_on))', _coconut_match_args, _coconut_match_kwargs)  #783 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[0]  #783 (line in Coconut source)
                        if not (  #783 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_27, Some if TYPE_CHECKING or _coconut_type(Some) is _coconut_type else _coconut_checkable(Some))):  #784 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (Some(t, _, go_on))', _coconut_match_args, _coconut_match_kwargs)  #783 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Some, 'Some', 3)  # type: _coconut_matched_fields  #783 (line in Coconut source)
                        if _coconut_match_temp_28 is None:  #783 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (Some(t, _, go_on))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_27, Some, 'Some', 3, ()))  #783 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_28[0]  #783 (line in Coconut source)
                        _coconut_match_set_name_go_on = _coconut_match_temp_28[2]  #783 (line in Coconut source)
                        if _coconut_match_kwargs:  #783 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (Some(t, _, go_on))', _coconut_match_args, _coconut_match_kwargs)  #783 (line in Coconut source)
                        t = _coconut_match_set_name_t  #783 (line in Coconut source)
                        go_on = _coconut_match_set_name_go_on  #783 (line in Coconut source)
                        return _coconut_tail_call_of(_then)(_yield_chunk(t), lambda: _decoding(go_on))  #784 (line in Coconut source)

                    return _coconut_tail_call_of(((_coconut_lambda_1)))(decode(bs))  #783 (line in Coconut source)

            if not _coconut_match_check_9:  #786 (line in Coconut source)
                if _coconut_match_args_len == 1:  #786 (line in Coconut source)
                    if not _coconut_match_kwargs:  #786 (line in Coconut source)
                        _coconut_match_check_9 = True  #786 (line in Coconut source)
                if _coconut_match_check_9:  #786 (line in Coconut source)

                    @_coconut_tco  #786 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #786 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #786 (line in Coconut source)
                        if TYPE_CHECKING:  #786 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut.unmatched  #786 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut.unmatched  #786 (line in Coconut source)
                            t = _coconut.unmatched  #786 (line in Coconut source)
                            rest = _coconut.unmatched  #786 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #786 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #786 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #786 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (Some(t, rest, _))', _coconut_match_args, _coconut_match_kwargs)  #786 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_args[0]  #786 (line in Coconut source)
                        if not (  #786 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_29, Some if TYPE_CHECKING or _coconut_type(Some) is _coconut_type else _coconut_checkable(Some))):  #787 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (Some(t, rest, _))', _coconut_match_args, _coconut_match_kwargs)  #786 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Some, 'Some', 3)  # type: _coconut_matched_fields  #786 (line in Coconut source)
                        if _coconut_match_temp_30 is None:  #786 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (Some(t, rest, _))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_29, Some, 'Some', 3, ()))  #786 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_30[0]  #786 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_30[1]  #786 (line in Coconut source)
                        if _coconut_match_kwargs:  #786 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (Some(t, rest, _))', _coconut_match_args, _coconut_match_kwargs)  #786 (line in Coconut source)
                        t = _coconut_match_set_name_t  #786 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #786 (line in Coconut source)
                        return _coconut_tail_call_of(_then)(  #787 (line in Coconut source)
                                _yield_chunk(t), lambda: _yield_chunk("\ufffd" * len(rest)))  #788 (line in Coconut source)

                    return _coconut_tail_call_of(((_coconut_lambda_2)))(decode(b""))  #786 (line in Coconut source)





            if not _coconut_match_check_9:  #781 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_6)  #781 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_5)  #780 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoding)  #779 (line in Coconut source)


decodeUtf8: Conduit[bytes, str] = _decoding(streamDecodeUtf8)  #795 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #795 (line in Coconut source)

#: decodeUtf8Lenient :: Monad m => ConduitT ByteString Text m ()
#: -- invalid bytes become U+FFFD
decodeUtf8Lenient: Conduit[bytes, str] = _decoding(_coconut_partial(streamDecodeUtf8With, lenientDecode))  #799 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #799 (line in Coconut source)


#: builderToByteString :: PrimMonad m => ConduitT Builder ByteString m ()
#: -- (the empty ones are left out)
builderToByteString: Conduit[Builder, bytes] = awaitForever(  #804 (line in Coconut source)
    _coconut_base_compose(toLazyByteString, (_yield_chunk, 0, False)))  #805 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #804 (line in Coconut source)
unsafeBuilderToByteString = builderToByteString  #807 (line in Coconut source)


if TYPE_CHECKING:  #810 (line in Coconut source)
    @_coconut_tco  #810 (line in Coconut source)
    def _flushed(x: Flush[Builder]) -> _C:  #810 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #812 (line in Coconut source)
        if _coconut.isinstance(x, Chunk):  #812 (line in Coconut source)
            builder = _coconut.data_fields_tuple(_coconut.fields_of(Chunk)(x))[0]  #812 (line in Coconut source)
            return ((lambda chunks: fuse(_yield_chunk(toLazyByteString(builder)), chunks)))(  #813 (line in Coconut source)
                map(Chunk))  #812 (line in Coconut source)
        flush = x  #815 (line in Coconut source)
        return _Yield(flush)  #815 (line in Coconut source)


#: builderToByteStringFlush :: PrimMonad m => ConduitT (Flush Builder) (Flush ByteString) m ()
else:  #810 (line in Coconut source)
    @_coconut_tco  #810 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Flush[Builder]', "return": '_C'})  #810 (line in Coconut source)
    def _flushed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #810 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #810 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #810 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #810 (line in Coconut source)
        if not _coconut_match_check_10:  #812 (line in Coconut source)
            if _coconut_match_args_len == 1:  #812 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #812 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Chunk if TYPE_CHECKING or _coconut_type(Chunk) is _coconut_type else _coconut_checkable(Chunk)):  #812 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #812 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #812 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_34[0]  #812 (line in Coconut source)
                        if not _coconut_match_kwargs:  #812 (line in Coconut source)
                            _coconut_match_check_10 = True  #812 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #812 (line in Coconut source)
                        _coconut_match_check_10 = None  #812 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_33, Chunk, 'Chunk', 1, ())  #812 (line in Coconut source)
            if _coconut_match_check_10:  #812 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #812 (line in Coconut source)

                return _coconut_tail_call_of(((lambda chunks: fuse(_yield_chunk(toLazyByteString(builder)), chunks))))(  #813 (line in Coconut source)
                    map(Chunk))  #812 (line in Coconut source)

        if not _coconut_match_check_10:  #815 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("flush" in _coconut_match_kwargs)):  #815 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flush")  #815 (line in Coconut source)
                _coconut_match_set_name_flush = _coconut_match_temp_35  #815 (line in Coconut source)
                if not _coconut_match_kwargs:  #815 (line in Coconut source)
                    _coconut_match_check_10 = True  #815 (line in Coconut source)
            if _coconut_match_check_10:  #815 (line in Coconut source)
                flush = _coconut_match_set_name_flush  #815 (line in Coconut source)

                return _coconut_tail_call_of(_Yield)(flush)  #815 (line in Coconut source)




        if not _coconut_match_check_10:  #810 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flushed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_7)  #810 (line in Coconut source)




builderToByteStringFlush: Conduit[Flush[Builder], Flush[bytes]] = awaitForever(_flushed)  #819 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #819 (line in Coconut source)


# Sinks that skip:


@_coconut_tco  #825 (line in Coconut source)
def drop(n: int) -> Sink[T.Any, Unit]:  #825 (line in Coconut source)
    """
    drop :: Monad m => Int -> ConduitT a o m ()
    -- skips n inputs. It doesn't yield the others, so use it with bind:
    --  drop(2) *> sinkList, not drop(2) .| sinkList
    """  #830 (line in Coconut source)
    if n > 0:  #831 (line in Coconut source)
        return _coconut_tail_call_of(_on_input)(lambda _: drop(n - 1))  #831 (line in Coconut source)
    return _done  #831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #825 (line in Coconut source)


@_coconut_tco  #834 (line in Coconut source)
def dropE(n: int) -> Sink[_Chunk, Unit]:  #834 (line in Coconut source)
    """
    dropE :: (Monad m, IsSequence seq) => Index seq -> ConduitT seq o m ()
    """  #837 (line in Coconut source)
    if n > 0:  #838 (line in Coconut source)
        return _coconut_tail_call_of(_on_input)(lambda x: _then(_leave(x[n:]), lambda: dropE(n - len(x))))  #838 (line in Coconut source)
    return _done  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropE)  #834 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #841 (line in Coconut source)

@_coconut_tco  #844 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool]) -> Sink[_coconut_typevar_A_14, Unit]:  #841 (line in Coconut source)
    """
    dropWhile :: Monad m => (a -> Bool) -> ConduitT a o m ()
    """  #844 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: dropWhile(pred) if pred(x) else leftover(x))  #845 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #841 (line in Coconut source)


@_coconut_tco  #848 (line in Coconut source)
def dropWhileE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[_Chunk, Unit]:  #848 (line in Coconut source)
    """
    dropWhileE :: (Monad m, IsSequence seq) => (Element seq -> Bool) -> ConduitT seq o m ()
    """  #851 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(  #852 (line in Coconut source)
        lambda x: leftover(x[_run_length(pred, x):]) if _run_length(pred, x) < len(  #853 (line in Coconut source)
            x  #854 (line in Coconut source)
        ) else dropWhileE(pred))  #855 (line in Coconut source)


# Sinks that fold:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileE)  #848 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #862 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #862 (line in Coconut source)

@_coconut_tco  #865 (line in Coconut source)
def foldl(func: _coconut.typing.Callable[[_coconut_typevar_B_10, _coconut_typevar_A_15], _coconut_typevar_B_10], acc: _coconut_typevar_B_10) -> Sink[_coconut_typevar_A_15, _coconut_typevar_B_10]:  #862 (line in Coconut source)
    """
    foldl :: Monad m => (a -> b -> a) -> a -> ConduitT b o m a
    """  #865 (line in Coconut source)
    if TYPE_CHECKING:  #867 (line in Coconut source)
        @_coconut_tco  #867 (line in Coconut source)
        def _coconut_where_go_on_4(x: Maybe[T.Any]) -> _C:  #867 (line in Coconut source)

            _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #869 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #869 (line in Coconut source)
                _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #869 (line in Coconut source)
                return foldl(func, func(acc, _coconut_case_x_5))  #869 (line in Coconut source)
            return _Return(acc)  #870 (line in Coconut source)


    else:  #867 (line in Coconut source)
        @_coconut_tco  #867 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #867 (line in Coconut source)
        def _coconut_where_go_on_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #867 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #867 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #867 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #867 (line in Coconut source)
            if not _coconut_match_check_11:  #869 (line in Coconut source)
                if _coconut_match_args_len == 1:  #869 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #869 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #869 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #869 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #869 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_37[0]  #869 (line in Coconut source)
                            if not _coconut_match_kwargs:  #869 (line in Coconut source)
                                _coconut_match_check_11 = True  #869 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #869 (line in Coconut source)
                            _coconut_match_check_11 = None  #869 (line in Coconut source)
                            _coconut_match_left_out_8 = (_coconut_match_temp_36, Just, 'Just', 1, ())  #869 (line in Coconut source)
                if _coconut_match_check_11:  #869 (line in Coconut source)
                    x = _coconut_match_set_name_x  #869 (line in Coconut source)

                    return _coconut_tail_call_of(foldl)(func, func(acc, x))  #869 (line in Coconut source)

            if not _coconut_match_check_11:  #870 (line in Coconut source)
                if _coconut_match_args_len == 1:  #870 (line in Coconut source)
                    if not _coconut_match_kwargs:  #870 (line in Coconut source)
                        _coconut_match_check_11 = True  #870 (line in Coconut source)
                if _coconut_match_check_11:  #870 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(acc)  #870 (line in Coconut source)



            if not _coconut_match_check_11:  #867 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_8)  #867 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_4)  #866 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #862 (line in Coconut source)


@_coconut_tco  #873 (line in Coconut source)
def foldlE(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any) -> Sink[_Chunk, T.Any]:  #873 (line in Coconut source)
    """
    foldlE :: (Monad m, MonoFoldable mono) => (a -> Element mono -> a) -> a -> ConduitT mono o m a
    """  #876 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda acc2, x: reduce(func, x, acc2), acc)  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlE)  #873 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #880 (line in Coconut source)

@_coconut_tco  #883 (line in Coconut source)
def foldl1(func: _coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_A_16], _coconut_typevar_A_16]) -> Sink[_coconut_typevar_A_16, Maybe[_coconut_typevar_A_16]]:  #880 (line in Coconut source)
    """
    foldl1 :: Monad m => (a -> a -> a) -> ConduitT a o m (Maybe a)
    """  #883 (line in Coconut source)
    @_coconut_tco  #884 (line in Coconut source)
    def _coconut_lambda_3(acc: Maybe[_coconut_typevar_A_16], x: _coconut_typevar_A_16):  #886 (line in Coconut source)
        if (isinstance)(acc, Just):  #888 (line in Coconut source)
            return _coconut_tail_call_of(Just)(  #886 (line in Coconut source)
                        func(acc.x, x))  #887 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #888 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #884 (line in Coconut source)
            lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_A_16": lambda: _coconut_typevar_A_16})  #886 (line in Coconut source)



    return _coconut_tail_call_of(foldl)((_coconut_lambda_3),  #884 (line in Coconut source)
        _none)  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #880 (line in Coconut source)


@_coconut_tco  #894 (line in Coconut source)
def _foldl1E(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Sink[_Chunk, Maybe[T.Any]]:  #894 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, foldl1(func))  #895 (line in Coconut source)


#: fold :: (Monad m, Monoid a) => ConduitT a o m a
#: -- all of the inputs, combined with <>
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldl1E)  #894 (line in Coconut source)


fold: Sink[T.Any, T.Any] = sinkLazy  #900 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #900 (line in Coconut source)


#: foldE :: (Monad m, MonoFoldable mono, Monoid (Element mono)) => ConduitT mono o m (Element mono)
foldE: Sink[_Chunk, T.Any] = fuse(concat, fold)  #904 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #904 (line in Coconut source)


@_coconut_tco  #907 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[T.Any, T.Any]:  #907 (line in Coconut source)
    """
    foldMap :: (Monad m, Monoid b) => (a -> b) -> ConduitT a o m b
    """  #910 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda acc, x: (mappend)(acc, func(x)), mempty)  #911 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #907 (line in Coconut source)


@_coconut_tco  #914 (line in Coconut source)
def foldMapE(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[_Chunk, T.Any]:  #914 (line in Coconut source)
    """
    foldMapE :: (Monad m, MonoFoldable mono, Monoid w) => (Element mono -> w) -> ConduitT mono o m w
    """  #917 (line in Coconut source)
    return _coconut_tail_call_of(foldlE)(lambda acc, x: (mappend)(acc, func(x)), mempty)  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapE)  #914 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #921 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #921 (line in Coconut source)

@_coconut_tco  #928 (line in Coconut source)
def foldWhile(  #921 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_17, _coconut_typevar_S_0], Either[T.Any, _coconut_typevar_S_0]],  #922 (line in Coconut source)
    state:  #923 (line in Coconut source)
    _coconut_typevar_S_0) -> Sink[_coconut_typevar_A_17, Either[T.Any, _coconut_typevar_S_0]]:  #924 (line in Coconut source)
    """
    foldWhile :: Monad m => (a -> s -> Either e s) -> s -> ConduitT a o m (Either e s)
    -- a fold that stops when func gives Left
    """  #928 (line in Coconut source)
    if TYPE_CHECKING:  #930 (line in Coconut source)
        @_coconut_tco  #930 (line in Coconut source)
        def _coconut_where_go_on_5(x: Maybe[T.Any]) -> _C:  #930 (line in Coconut source)

            _coconut_case_fields_11 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #932 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #932 (line in Coconut source)
                _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #932 (line in Coconut source)
                return ((lambda r: foldWhile(func, r.x) if (isinstance)(r, Right) else _Return(r)))(  #933 (line in Coconut source)
                    func(_coconut_case_x_6, state))  #932 (line in Coconut source)
            return _Return(Right(state))  #935 (line in Coconut source)


    else:  #930 (line in Coconut source)
        @_coconut_tco  #930 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #930 (line in Coconut source)
        def _coconut_where_go_on_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #930 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #930 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #930 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #930 (line in Coconut source)
            if not _coconut_match_check_12:  #932 (line in Coconut source)
                if _coconut_match_args_len == 1:  #932 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #932 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #932 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Just, 'Just', 1)  # type: _coconut_matched_fields  #932 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #932 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_39[0]  #932 (line in Coconut source)
                            if not _coconut_match_kwargs:  #932 (line in Coconut source)
                                _coconut_match_check_12 = True  #932 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #932 (line in Coconut source)
                            _coconut_match_check_12 = None  #932 (line in Coconut source)
                            _coconut_match_left_out_9 = (_coconut_match_temp_38, Just, 'Just', 1, ())  #932 (line in Coconut source)
                if _coconut_match_check_12:  #932 (line in Coconut source)
                    x = _coconut_match_set_name_x  #932 (line in Coconut source)

                    return _coconut_tail_call_of(((lambda r: foldWhile(func, r.x) if (isinstance)(r, Right) else _Return(r))))(  #933 (line in Coconut source)
                        func(x, state))  #932 (line in Coconut source)

            if not _coconut_match_check_12:  #935 (line in Coconut source)
                if _coconut_match_args_len == 1:  #935 (line in Coconut source)
                    if not _coconut_match_kwargs:  #935 (line in Coconut source)
                        _coconut_match_check_12 = True  #935 (line in Coconut source)
                if _coconut_match_check_12:  #935 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(Right(state))  #935 (line in Coconut source)



            if not _coconut_match_check_12:  #930 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_9)  #930 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_5)  #929 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldWhile)  #921 (line in Coconut source)


@_coconut_tco  #938 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any) -> Sink[T.Any, T.Any]:  #938 (line in Coconut source)
    """
    foldM :: Monad m => (a -> b -> m a) -> a -> ConduitT b o m a
    """  #941 (line in Coconut source)
    if TYPE_CHECKING:  #943 (line in Coconut source)
        @_coconut_tco  #943 (line in Coconut source)
        def _coconut_where_go_on_6(x: Maybe[T.Any]) -> _C:  #943 (line in Coconut source)

            _coconut_case_fields_12 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #945 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #945 (line in Coconut source)
                _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #945 (line in Coconut source)
                return _run(func(acc, _coconut_case_x_7), _coconut_partial(foldM, func))  #945 (line in Coconut source)
            return _Return(acc)  #946 (line in Coconut source)


    else:  #943 (line in Coconut source)
        @_coconut_tco  #943 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #943 (line in Coconut source)
        def _coconut_where_go_on_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #943 (line in Coconut source)

            _coconut_match_check_13 = False  # type: _coconut.bool  #943 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #943 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #943 (line in Coconut source)
            if not _coconut_match_check_13:  #945 (line in Coconut source)
                if _coconut_match_args_len == 1:  #945 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #945 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #945 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Just, 'Just', 1)  # type: _coconut_matched_fields  #945 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #945 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_41[0]  #945 (line in Coconut source)
                            if not _coconut_match_kwargs:  #945 (line in Coconut source)
                                _coconut_match_check_13 = True  #945 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #945 (line in Coconut source)
                            _coconut_match_check_13 = None  #945 (line in Coconut source)
                            _coconut_match_left_out_10 = (_coconut_match_temp_40, Just, 'Just', 1, ())  #945 (line in Coconut source)
                if _coconut_match_check_13:  #945 (line in Coconut source)
                    x = _coconut_match_set_name_x  #945 (line in Coconut source)

                    return _coconut_tail_call_of(_run)(func(acc, x), _coconut_partial(foldM, func))  #945 (line in Coconut source)

            if not _coconut_match_check_13:  #946 (line in Coconut source)
                if _coconut_match_args_len == 1:  #946 (line in Coconut source)
                    if not _coconut_match_kwargs:  #946 (line in Coconut source)
                        _coconut_match_check_13 = True  #946 (line in Coconut source)
                if _coconut_match_check_13:  #946 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(acc)  #946 (line in Coconut source)



            if not _coconut_match_check_13:  #943 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_13 is None and _coconut_match_left_out_10)  #943 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_6)  #942 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #938 (line in Coconut source)


@_coconut_tco  #949 (line in Coconut source)
def foldME(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any) -> Sink[_Chunk, T.Any]:  #949 (line in Coconut source)
    """
    foldME :: (Monad m, MonoFoldable mono) => (a -> Element mono -> m a) -> a -> ConduitT mono o m a
    """  #952 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, foldM(func, acc))  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldME)  #949 (line in Coconut source)


@_coconut_tco  #956 (line in Coconut source)
def foldMapM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[T.Any, T.Any]:  #956 (line in Coconut source)
    """
    foldMapM :: (Monad m, Monoid w) => (a -> m w) -> ConduitT a o m w
    """  #959 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(mapM(func), foldMap(ident))  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapM)  #956 (line in Coconut source)


@_coconut_tco  #963 (line in Coconut source)
def foldMapME(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[_Chunk, T.Any]:  #963 (line in Coconut source)
    """
    foldMapME :: (Monad m, MonoFoldable mono, Monoid w) => (Element mono -> m w) -> ConduitT mono o m w
    """  #966 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, foldMapM(func))  #967 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapME)  #963 (line in Coconut source)


@_coconut_tco  #970 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[T.Any, Unit]:  #970 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m ()) -> ConduitT a o m ()
    """  #973 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(_coconut_base_compose(func, (_Action, 0, False)))  #974 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #970 (line in Coconut source)


@_coconut_tco  #977 (line in Coconut source)
def mapM_E(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[_Chunk, Unit]:  #977 (line in Coconut source)
    """
    mapM_E :: (Monad m, MonoFoldable mono) => (Element mono -> m ()) -> ConduitT mono o m ()
    """  #980 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, mapM_(func))  #981 (line in Coconut source)


#: length :: (Monad m, Num len) => ConduitT a o m len
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_E)  #977 (line in Coconut source)


length: Sink[T.Any, int] = foldl(lambda n, _: n + 1, 0)  #985 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #985 (line in Coconut source)


#: lengthE :: (Monad m, Num len, MonoFoldable mono) => ConduitT mono o m len
lengthE: Sink[_Chunk, int] = foldl(lambda n, x: n + len(x), 0)  #989 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #989 (line in Coconut source)


@_coconut_tco  #992 (line in Coconut source)
def lengthIf(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[T.Any, int]:  #992 (line in Coconut source)
    """
    lengthIf :: (Monad m, Num len) => (a -> Bool) -> ConduitT a o m len
    """  #995 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda n, x: n + 1 if pred(x) else n, 0)  #996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lengthIf)  #992 (line in Coconut source)


@_coconut_tco  #999 (line in Coconut source)
def lengthIfE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[_Chunk, int]:  #999 (line in Coconut source)
    """
    lengthIfE :: (Monad m, Num len, MonoFoldable mono) => (Element mono -> Bool) -> ConduitT mono o m len
    """  #1002 (line in Coconut source)
    return _coconut_tail_call_of(foldlE)(lambda n, x: n + 1 if pred(x) else n, 0)  #1003 (line in Coconut source)


#: sum :: (Monad m, Num a) => ConduitT a o m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lengthIfE)  #999 (line in Coconut source)


sum: Sink[T.Any, T.Any] = foldl((_coconut.operator.add), 0)  #1007 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1007 (line in Coconut source)


#: sumE :: (Monad m, MonoFoldable mono, Num (Element mono)) => ConduitT mono o m (Element mono)
sumE: Sink[_Chunk, T.Any] = foldlE((_coconut.operator.add), 0)  #1011 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1011 (line in Coconut source)


#: product :: (Monad m, Num a) => ConduitT a o m a
product: Sink[T.Any, T.Any] = foldl((_coconut.operator.mul), 1)  #1015 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1015 (line in Coconut source)


#: productE :: (Monad m, MonoFoldable mono, Num (Element mono)) => ConduitT mono o m (Element mono)
productE: Sink[_Chunk, T.Any] = foldlE((_coconut.operator.mul), 1)  #1019 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1019 (line in Coconut source)


# (as with Data.List's maximum, the last of equal ones is the greatest)


def _greater(x: T.Any, y: T.Any) -> T.Any:  #1025 (line in Coconut source)
    return x if x > y else y  #1025 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_greater)  #1025 (line in Coconut source)


def _lesser(x: T.Any, y: T.Any) -> T.Any:  #1028 (line in Coconut source)
    return y if y < x else x  #1028 (line in Coconut source)


#: maximum :: (Monad m, Ord a) => ConduitT a o m (Maybe a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lesser)  #1028 (line in Coconut source)


maximum: Sink[T.Any, Maybe[T.Any]] = foldl1(_greater)  #1032 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1032 (line in Coconut source)


#: maximumE :: (Monad m, IsSequence seq, Ord (Element seq)) => ConduitT seq o m (Maybe (Element seq))
maximumE: Sink[_Chunk, Maybe[T.Any]] = _foldl1E(_greater)  #1036 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1036 (line in Coconut source)


#: minimum :: (Monad m, Ord a) => ConduitT a o m (Maybe a)
minimum: Sink[T.Any, Maybe[T.Any]] = foldl1(_lesser)  #1040 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1040 (line in Coconut source)


#: minimumE :: (Monad m, IsSequence seq, Ord (Element seq)) => ConduitT seq o m (Maybe (Element seq))
minimumE: Sink[_Chunk, Maybe[T.Any]] = _foldl1E(_lesser)  #1044 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1044 (line in Coconut source)


#: last :: Monad m => ConduitT a o m (Maybe a)
@_coconut_tco  #1048 (line in Coconut source)
def _coconut_lambda_4(_acc: Maybe[T.Any], x):  #1048 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #1048 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #1048 (line in Coconut source)




last: Sink[T.Any, Maybe[T.Any]] = foldl((_coconut_lambda_4), _none)  #1048 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1048 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #1051 (line in Coconut source)

@_coconut_tco  #1054 (line in Coconut source)
def lastDef(default: _coconut_typevar_A_18) -> Sink[_coconut_typevar_A_18, _coconut_typevar_A_18]:  #1051 (line in Coconut source)
    """
    lastDef :: Monad m => a -> ConduitT a o m a
    """  #1054 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda _, x: x, default)  #1055 (line in Coconut source)


#: lastE :: (Monad m, IsSequence seq) => ConduitT seq o m (Maybe (Element seq))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastDef)  #1051 (line in Coconut source)


@_coconut_tco  #1059 (line in Coconut source)
def _coconut_lambda_5(acc: Maybe[T.Any], x):  #1060 (line in Coconut source)
    if x:  #1060 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x[-1])  #1060 (line in Coconut source)
    return acc  #1060 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5)  #1059 (line in Coconut source)




lastE: Sink[_Chunk, Maybe[T.Any]] = foldl(  #1059 (line in Coconut source)
    (_coconut_lambda_5), _none)  #1060 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1059 (line in Coconut source)


#: asum :: (Monad m, Alternative f) => ConduitT (f a) o m (f a)
asum: Sink[T.Any, T.Any] = foldl(alt, empty)  #1065 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1065 (line in Coconut source)


# Sinks that stop when they've found what they want:


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #1071 (line in Coconut source)

@_coconut_tco  #1074 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_19], bool]) -> Sink[_coconut_typevar_A_19, Maybe[_coconut_typevar_A_19]]:  #1071 (line in Coconut source)
    """
    find :: Monad m => (a -> Bool) -> ConduitT a o m (Maybe a)
    """  #1074 (line in Coconut source)
    if TYPE_CHECKING:  #1076 (line in Coconut source)
        @_coconut_tco  #1076 (line in Coconut source)
        def _coconut_where_go_on_7(x: Maybe[T.Any]) -> _C:  #1076 (line in Coconut source)

            _coconut_case_instance_0 = _coconut.instance_of(Just, _coconut.typing.cast(Just, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1078 (line in Coconut source)
            if _coconut.is_instance(x, _coconut_case_instance_0):  #1079 (line in Coconut source)
                found = x  #1079 (line in Coconut source)
                return (_Return(found) if pred(found.x) else find(pred))  #1079 (line in Coconut source)
            return _Return(nothing)  #1081 (line in Coconut source)


    else:  #1076 (line in Coconut source)
        @_coconut_tco  #1076 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #1076 (line in Coconut source)
        def _coconut_where_go_on_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1076 (line in Coconut source)

            _coconut_match_check_14 = False  # type: _coconut.bool  #1076 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1076 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1076 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #1076 (line in Coconut source)
            if not _coconut_match_check_14:  #1078 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1078 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #1078 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #1078 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_42, Just):  #1078 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_42  #1078 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1078 (line in Coconut source)
                            _coconut_match_check_14 = True  #1078 (line in Coconut source)
                if _coconut_match_check_14:  #1078 (line in Coconut source)
                    found = _coconut_match_set_name_found  #1078 (line in Coconut source)

                    if pred(found.x):  #1079 (line in Coconut source)
                        return _coconut_tail_call_of(_Return)(found)  #1079 (line in Coconut source)
                    return _coconut_tail_call_of(find)(pred)  #1079 (line in Coconut source)

            if not _coconut_match_check_14:  #1081 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #1081 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1081 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1081 (line in Coconut source)
                        _coconut_match_check_14 = True  #1081 (line in Coconut source)
                if _coconut_match_check_14:  #1081 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(nothing)  #1081 (line in Coconut source)



            if _coconut_match_check_14 is False:  #1076 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs)  #1076 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_7)  #1075 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #1071 (line in Coconut source)


@_coconut_tco  #1084 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[T.Any, bool]:  #1084 (line in Coconut source)
    """
    any :: Monad m => (a -> Bool) -> ConduitT a o m Bool
    """  #1087 (line in Coconut source)
    return _coconut_tail_call_of(find(pred).__fmap__)(_coconut_complex_partial(isinstance, {1: Just}, 2, ()))  #1088 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #1084 (line in Coconut source)


@_coconut_tco  #1091 (line in Coconut source)
def anyE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[_Chunk, bool]:  #1091 (line in Coconut source)
    """
    anyE :: (Monad m, MonoFoldable mono) => (Element mono -> Bool) -> ConduitT mono o m Bool
    """  #1094 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, any(pred))  #1095 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyE)  #1091 (line in Coconut source)


@_coconut_tco  #1098 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[T.Any, bool]:  #1098 (line in Coconut source)
    """
    all :: Monad m => (a -> Bool) -> ConduitT a o m Bool
    """  #1101 (line in Coconut source)
    return _coconut_tail_call_of(any(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False))).__fmap__)((_coconut.operator.not_))  #1102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #1098 (line in Coconut source)


@_coconut_tco  #1105 (line in Coconut source)
def allE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[_Chunk, bool]:  #1105 (line in Coconut source)
    """
    allE :: (Monad m, MonoFoldable mono) => (Element mono -> Bool) -> ConduitT mono o m Bool
    """  #1108 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, all(pred))  #1109 (line in Coconut source)


#: and :: Monad m => ConduitT Bool o m Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(allE)  #1105 (line in Coconut source)


and_: Sink[bool, bool] = all(ident)  #1113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1113 (line in Coconut source)


#: andE :: (Monad m, MonoFoldable mono, Element mono ~ Bool) => ConduitT mono o m Bool
andE: Sink[_Chunk, bool] = allE(ident)  #1117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1117 (line in Coconut source)


#: or :: Monad m => ConduitT Bool o m Bool
or_: Sink[bool, bool] = any(ident)  #1121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1121 (line in Coconut source)


#: orE :: (Monad m, MonoFoldable mono, Element mono ~ Bool) => ConduitT mono o m Bool
orE: Sink[_Chunk, bool] = anyE(ident)  #1125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1125 (line in Coconut source)


@_coconut_tco  #1128 (line in Coconut source)
def elem(x: T.Any) -> Sink[T.Any, bool]:  #1128 (line in Coconut source)
    """
    elem :: (Monad m, Eq a) => a -> ConduitT a o m Bool
    """  #1131 (line in Coconut source)
    return _coconut_tail_call_of(any)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #1132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #1128 (line in Coconut source)


@_coconut_tco  #1135 (line in Coconut source)
def elemE(x: T.Any) -> Sink[_Chunk, bool]:  #1135 (line in Coconut source)
    """
    elemE :: (Monad m, IsSequence seq, Eq (Element seq)) => Element seq -> ConduitT seq o m Bool
    """  #1138 (line in Coconut source)
    return _coconut_tail_call_of(any)(lambda chunk: x in chunk)  #1139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemE)  #1135 (line in Coconut source)


@_coconut_tco  #1142 (line in Coconut source)
def notElem(x: T.Any) -> Sink[T.Any, bool]:  #1142 (line in Coconut source)
    """
    notElem :: (Monad m, Eq a) => a -> ConduitT a o m Bool
    """  #1145 (line in Coconut source)
    return _coconut_tail_call_of(elem(x).__fmap__)((_coconut.operator.not_))  #1146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #1142 (line in Coconut source)


@_coconut_tco  #1149 (line in Coconut source)
def notElemE(x: T.Any) -> Sink[_Chunk, bool]:  #1149 (line in Coconut source)
    """
    notElemE :: (Monad m, IsSequence seq, Eq (Element seq)) => Element seq -> ConduitT seq o m Bool
    """  #1152 (line in Coconut source)
    return _coconut_tail_call_of(elemE(x).__fmap__)((_coconut.operator.not_))  #1153 (line in Coconut source)


# The next inputs:

#: awaitNonNull :: (Monad m, MonoFoldable a) => ConduitT a o m (Maybe (NonNull a))
#: -- the next chunk that isn't empty
if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElemE)  #1149 (line in Coconut source)


awaitNonNull: Sink[_Chunk, Maybe[_Chunk]] = find(bool)  #1160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1160 (line in Coconut source)

#: head :: Monad m => ConduitT a o m (Maybe a)
#: head = await
head: Sink[T.Any, Maybe[T.Any]] = await_  #1164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1164 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1167 (line in Coconut source)

@_coconut_tco  #1170 (line in Coconut source)
def headDef(default: _coconut_typevar_A_20) -> Sink[_coconut_typevar_A_20, _coconut_typevar_A_20]:  #1167 (line in Coconut source)
    """
    headDef :: Monad m => a -> ConduitT a o m a
    """  #1170 (line in Coconut source)
    return _coconut_tail_call_of(head.__fmap__)(_coconut_partial(maybe, default, ident))  #1171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headDef)  #1167 (line in Coconut source)


@_coconut_tco  #1174 (line in Coconut source)
def _first(chunk: Maybe[_Chunk]) -> _C:  #1174 (line in Coconut source)
    _coconut_match_to_1 = chunk  #1175 (line in Coconut source)
    _coconut_match_check_15 = False  #1175 (line in Coconut source)
    if TYPE_CHECKING:  #1175 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #1175 (line in Coconut source)
        x = _coconut.unmatched  #1175 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1175 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #1175 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #1175 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_43[0]  #1175 (line in Coconut source)
            _coconut_match_check_15 = True  #1175 (line in Coconut source)
    if _coconut_match_check_15:  #1175 (line in Coconut source)
        x = _coconut_match_set_name_x  #1175 (line in Coconut source)
    if _coconut_match_check_15:  #1175 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_leave(x[1:]), lambda: _Return(Just(x[0])))  #1176 (line in Coconut source)
    elif TYPE_CHECKING:  #1176 (line in Coconut source)
        assert not _coconut.isinstance(chunk, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #1176 (line in Coconut source)
    return _coconut_tail_call_of(_Return)(nothing)  #1177 (line in Coconut source)


#: headE :: (Monad m, IsSequence seq) => ConduitT seq o m (Maybe (Element seq))
#: -- the next element
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #1174 (line in Coconut source)


headE: Sink[_Chunk, Maybe[T.Any]] = _Under(awaitNonNull, _Then(_first))  #1182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1182 (line in Coconut source)


@_coconut_tco  #1185 (line in Coconut source)
def _back(func: _coconut.typing.Callable[[T.Any], T.Any], x: Maybe[T.Any]) -> _C:  #1185 (line in Coconut source)
    """Puts x back, if there is one, and gives func on it."""  #1186 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_maybe_do(leftover, x), lambda: _Return(func(x)))  #1187 (line in Coconut source)


#: peek :: Monad m => ConduitT a o m (Maybe a)
#: -- the next input, which stays there
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_back)  #1185 (line in Coconut source)


peek: Sink[T.Any, Maybe[T.Any]] = _Under(await_, _Then(_coconut_partial(_back, ident)))  #1192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1192 (line in Coconut source)

#: peekE :: (Monad m, MonoFoldable mono) => ConduitT mono o m (Maybe (Element mono))
peekE: Sink[_Chunk, Maybe[T.Any]] = _Under(awaitNonNull, _Then(_coconut_partial(_back, _coconut_partial(fmap, _coconut.operator.itemgetter((0))))))  #1195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1195 (line in Coconut source)

#: null :: Monad m => ConduitT a o m Bool
#: -- whether there isn't any more input
null: Sink[T.Any, bool] = _Under(await_, _Then(_coconut_lambda_partial(_back, lambda x: not (isinstance)(x, Just))))  #1199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1199 (line in Coconut source)

#: nullE :: (Monad m, MonoFoldable mono) => ConduitT mono o m Bool
nullE: Sink[_Chunk, bool] = _Under(  #1202 (line in Coconut source)
    awaitNonNull, _Then(_coconut_lambda_partial(_back, lambda x: not (isinstance)(x, Just))))  #1203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1202 (line in Coconut source)


# Sinks that write:


@_coconut_tco  #1210 (line in Coconut source)
def sinkHandle(handle: T.Any) -> Sink[bytes, Unit]:  #1210 (line in Coconut source)
    """
    sinkHandle :: MonadIO m => Handle -> ConduitT ByteString o m ()
    -- (doesn't flush or close the handle)
    """  #1214 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda bs: liftIO(_B.hPut(handle, bs)))  #1215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkHandle)  #1210 (line in Coconut source)


@_coconut_tco  #1218 (line in Coconut source)
def sinkIOHandle(open: IO[T.Any]) -> Sink[bytes, Unit]:  #1218 (line in Coconut source)
    """
    sinkIOHandle :: MonadResource m => IO Handle -> ConduitT ByteString o m ()
    """  #1221 (line in Coconut source)
    return _coconut_tail_call_of(bracketP)(open, _IO.hClose, sinkHandle)  #1222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkIOHandle)  #1218 (line in Coconut source)


@_coconut_tco  #1225 (line in Coconut source)
def sinkFile(path: str) -> Sink[bytes, Unit]:  #1225 (line in Coconut source)
    """
    sinkFile :: MonadResource m => FilePath -> ConduitT ByteString o m ()
    """  #1228 (line in Coconut source)
    return _coconut_tail_call_of(sinkIOHandle)(_IO.openBinaryFile(path, _IO.WriteMode()))  #1229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkFile)  #1225 (line in Coconut source)


sinkFileBS = sinkFile  #1232 (line in Coconut source)


@_coconut_tco  #1235 (line in Coconut source)
def _beside(path: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #1235 (line in Coconut source)
    """A temporary file that can be moved to path."""  #1236 (line in Coconut source)
    return _coconut_tail_call_of(_IO.openBinaryTempFile)(takeDirectory(path), takeFileName(path) + ".tmp")  #1237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beside)  #1235 (line in Coconut source)


@_coconut_tco  #1240 (line in Coconut source)
def _discard(file: (_coconut.typing.Tuple[str, T.Any])) -> IO[Unit]:  #1240 (line in Coconut source)
    """Closes and removes a temporary file, if it's still there."""  #1241 (line in Coconut source)
    @_coconut_tco  #1242 (line in Coconut source)
    def _coconut_lambda_6(e: FileNotFoundError):  #1244 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #1244 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None,  #1242 (line in Coconut source)
        lambda: {"FileNotFoundError": lambda: FileNotFoundError})  #1244 (line in Coconut source)



    return _coconut_tail_call_of(finally_)(  #1242 (line in Coconut source)
        _IO.hClose(file[1]),  #1243 (line in Coconut source)
        catch(removeFile(file[0]), _coconut_lambda_6))  #1244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discard)  #1240 (line in Coconut source)


@_coconut_tco  #1248 (line in Coconut source)
def _keep(path: str, file: (_coconut.typing.Tuple[str, T.Any])) -> IO[Unit]:  #1248 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_IO.hClose(file[1]), renameFile(file[0], path))  #1249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #1248 (line in Coconut source)


@_coconut_tco  #1253 (line in Coconut source)
def sinkFileCautious(path: str) -> Sink[bytes, Unit]:  #1253 (line in Coconut source)
    """
    sinkFileCautious :: MonadResource m => FilePath -> ConduitM ByteString o m ()
    -- writes to a temporary file, which replaces the one at path at the end;
    --  if something fails before that, the one at path stays as it was
    """  #1258 (line in Coconut source)
    return _coconut_tail_call_of(bracketP)(  #1259 (line in Coconut source)
        _beside(path),  #1260 (line in Coconut source)
        _discard,  #1261 (line in Coconut source)
        lambda file: _then(sinkHandle(file[1]), lambda: _Action(liftIO(_keep(path, file)))))  #1262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkFileCautious)  #1253 (line in Coconut source)


@_coconut_tco  #1266 (line in Coconut source)
def sinkTempFile(directory: str, template: str) -> Sink[bytes, str]:  #1266 (line in Coconut source)
    """
    sinkTempFile :: MonadResource m => FilePath -> String -> ConduitM ByteString o m FilePath
    -- writes to a new file, which is removed at the end of the ResourceT, and
    --  gives its path
    """  #1271 (line in Coconut source)
    if TYPE_CHECKING:  #1272 (line in Coconut source)
        _coconut_lambda_7 = (  #1273 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #1272 (line in Coconut source)
            _then(  #1273 (line in Coconut source)
                sinkHandle(handle),  #1274 (line in Coconut source)
                lambda: _run(liftIO(_IO.hClose(handle)), lambda _: _Return(path))))) for [_coconut_wildcard, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #1275 (line in Coconut source)
            [path, handle] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #1272 (line in Coconut source)
    else:  #1272 (line in Coconut source)
        @_coconut_tco  #1272 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1272 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1272 (line in Coconut source)
            if TYPE_CHECKING:  #1272 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #1272 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut.unmatched  #1272 (line in Coconut source)
                path = _coconut.unmatched  #1272 (line in Coconut source)
                handle = _coconut.unmatched  #1272 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1272 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1272 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, (path, handle)))', _coconut_match_args, _coconut_match_kwargs)  #1272 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_match_args[0]  #1272 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_44, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_44) == 2)):  #1272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, (path, handle)))', _coconut_match_args, _coconut_match_kwargs)  #1272 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_match_temp_44[1]  #1272 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_45, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_45) == 2)):  #1272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, (path, handle)))', _coconut_match_args, _coconut_match_kwargs)  #1272 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_45[0]  #1272 (line in Coconut source)
            _coconut_match_set_name_handle = _coconut_match_temp_45[1]  #1272 (line in Coconut source)
            if _coconut_match_kwargs:  #1272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, (path, handle)))', _coconut_match_args, _coconut_match_kwargs)  #1272 (line in Coconut source)
            path = _coconut_match_set_name_path  #1272 (line in Coconut source)
            handle = _coconut_match_set_name_handle  #1272 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #1272 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, (path, handle)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1272 (line in Coconut source)
            return _coconut_tail_call_of(_then)(  #1273 (line in Coconut source)
                    sinkHandle(handle),  #1274 (line in Coconut source)
                    lambda: _run(liftIO(_IO.hClose(handle)), lambda _: _Return(path)))  #1275 (line in Coconut source)

    return _coconut_tail_call_of(_run)(allocate(_IO.openBinaryTempFile(directory, template), _discard), ((lambda _coconut_lambda_arg_0: ([((  #1272 (line in Coconut source)
        _then(  #1273 (line in Coconut source)
            sinkHandle(handle),  #1274 (line in Coconut source)
            lambda: _run(liftIO(_IO.hClose(handle)), lambda _: _Return(path))))) for [_coconut_wildcard, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #1275 (line in Coconut source)
        [path, handle] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7))  #1272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkTempFile)  #1266 (line in Coconut source)


@_coconut_tco  #1280 (line in Coconut source)
def sinkSystemTempFile(template: str) -> Sink[bytes, str]:  #1280 (line in Coconut source)
    """
    sinkSystemTempFile :: MonadResource m => String -> ConduitM ByteString o m FilePath
    """  #1283 (line in Coconut source)
    return _coconut_tail_call_of(_run)(liftIO(getTemporaryDirectory), _coconut_complex_partial(sinkTempFile, {1: template}, 2, ()))  #1284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkSystemTempFile)  #1280 (line in Coconut source)


@_coconut_tco  #1287 (line in Coconut source)
def withSinkFile(path: str, use: _coconut.typing.Callable[[Sink[bytes, Unit]], T.Any]) -> T.Any:  #1287 (line in Coconut source)
    """
    withSinkFile :: (MonadUnliftIO m, MonadIO n) => FilePath -> (ConduitM ByteString o n () -> m a) -> m a
    -- sinkFile, without a ResourceT
    """  #1291 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: _IO.withBinaryFile(path, _IO.WriteMode(), _coconut_base_compose(sinkHandle, (use, 0, False), (run, 0, False))))  #1292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSinkFile)  #1287 (line in Coconut source)


@_coconut_tco  #1295 (line in Coconut source)
def withSinkFileBuilder(path: str, use: _coconut.typing.Callable[[Sink[Builder, Unit]], T.Any]) -> T.Any:  #1295 (line in Coconut source)
    """
    withSinkFileBuilder :: (MonadUnliftIO m, MonadIO n) => FilePath -> (ConduitM Builder o n () -> m a) -> m a
    """  #1298 (line in Coconut source)
    return _coconut_tail_call_of(control)(  #1299 (line in Coconut source)
        lambda run: _IO.withBinaryFile(  #1300 (line in Coconut source)
            path, _IO.WriteMode(), _coconut_base_compose(sinkHandleBuilder, (use, 0, False), (run, 0, False))))  #1301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSinkFileBuilder)  #1295 (line in Coconut source)


@_coconut_tco  #1306 (line in Coconut source)
def withSinkFileCautious(path: str, use: _coconut.typing.Callable[[Sink[bytes, Unit]], T.Any]) -> T.Any:  #1306 (line in Coconut source)
    """
    withSinkFileCautious :: (MonadUnliftIO m, MonadIO n) => FilePath -> (ConduitM ByteString o n () -> m a) -> m a
    -- sinkFileCautious, without a ResourceT
    """  #1310 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: bracket(_beside(path), _discard, lambda file:  #1311 (line in Coconut source)
        ((bind)(  #1313 (line in Coconut source)
        run(use(sinkHandle(file[1]))),  #1312 (line in Coconut source)
        (lambda result: (seqM)(_keep(path, file), pure(result)))))))  #1313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSinkFileCautious)  #1306 (line in Coconut source)


@_coconut_tco  #1317 (line in Coconut source)
def sinkHandleBuilder(handle: T.Any) -> Sink[Builder, Unit]:  #1317 (line in Coconut source)
    """
    sinkHandleBuilder :: MonadIO m => Handle -> ConduitM Builder o m ()
    """  #1320 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda builder: liftIO(hPutBuilder(handle, builder)))  #1321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkHandleBuilder)  #1317 (line in Coconut source)


@_coconut_tco  #1324 (line in Coconut source)
def sinkHandleFlush(handle: T.Any) -> Sink[Flush[bytes], Unit]:  #1324 (line in Coconut source)
    """
    sinkHandleFlush :: MonadIO m => Handle -> ConduitM (Flush ByteString) o m ()
    """  #1327 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(  #1328 (line in Coconut source)
        lambda x: liftIO(_B.hPut(handle, x.x) if (isinstance)(x, Chunk) else _IO.hFlush(handle)))  #1329 (line in Coconut source)


#: print :: (Show a, MonadIO m) => ConduitT a o m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkHandleFlush)  #1324 (line in Coconut source)


print: Sink[T.Any, Unit] = mapM_(_coconut_base_compose(_print, (liftIO, 0, False)))  #1334 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1334 (line in Coconut source)

#: stdout :: MonadIO m => ConduitT ByteString o m ()
stdout: Sink[bytes, Unit] = sinkHandle(_IO.stdout)  #1337 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1337 (line in Coconut source)

#: stderr :: MonadIO m => ConduitT ByteString o m ()
stderr: Sink[bytes, Unit] = sinkHandle(_IO.stderr)  #1340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1340 (line in Coconut source)


# Using one stream to divide up another:


@_coconut_tco  #1346 (line in Coconut source)
def mapAccumS(  #1346 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], Sink[T.Any, T.Any]],  #1347 (line in Coconut source)
    state: T.Any,  #1348 (line in Coconut source)
    source: Source[T.Any]  #1349 (line in Coconut source)
    ) -> Sink[T.Any, T.Any]:  #1350 (line in Coconut source)
    """
    mapAccumS :: Monad m => (a -> s -> ConduitT b Void m s) -> s -> ConduitT () b m () -> ConduitT a Void m s
    -- for each input, runs the sink func(input, state) on some more of source,
    --  which gives the next state
    """  #1355 (line in Coconut source)
    @_coconut_tco  #1356 (line in Coconut source)
    def _coconut_where_go_0(rest: SealedConduitT[T.Any, T.Any, T.Any], s: T.Any) -> _C:  #1357 (line in Coconut source)
        if TYPE_CHECKING:  #1359 (line in Coconut source)
            @_coconut_tco  #1359 (line in Coconut source)
            def _coconut_where_on_input_6(x: Maybe[T.Any]) -> _C:  #1359 (line in Coconut source)

                _coconut_case_fields_13 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1361 (line in Coconut source)
                if _coconut.isinstance(x, Just):  #1361 (line in Coconut source)
                    _coconut_case_x_8 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #1361 (line in Coconut source)
                    if TYPE_CHECKING:  #1361 (line in Coconut source)
                        _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(_coconut_where_go_0(rest2, s2)) for [rest2, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1363 (line in Coconut source)
                    else:  #1361 (line in Coconut source)
                        @_coconut_tco  #1361 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #1361 (line in Coconut source)
                        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1361 (line in Coconut source)
                            if TYPE_CHECKING:  #1361 (line in Coconut source)
                                _coconut_match_set_name_rest2 = _coconut.unmatched  #1361 (line in Coconut source)
                                _coconut_match_set_name_s2 = _coconut.unmatched  #1361 (line in Coconut source)
                                rest2 = _coconut.unmatched  #1363 (line in Coconut source)
                                s2 = _coconut.unmatched  #1363 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1363 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1361 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #1361 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((rest2, s2))', _coconut_match_args, _coconut_match_kwargs)  #1361 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_args[0]  #1361 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_46, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_46) == 2)):  #1361 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((rest2, s2))', _coconut_match_args, _coconut_match_kwargs)  #1361 (line in Coconut source)
                            _coconut_match_set_name_rest2 = _coconut_match_temp_46[0]  #1361 (line in Coconut source)
                            _coconut_match_set_name_s2 = _coconut_match_temp_46[1]  #1361 (line in Coconut source)
                            if _coconut_match_kwargs:  #1361 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((rest2, s2))', _coconut_match_args, _coconut_match_kwargs)  #1361 (line in Coconut source)
                            rest2 = _coconut_match_set_name_rest2  #1361 (line in Coconut source)
                            s2 = _coconut_match_set_name_s2  #1361 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #1361 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((rest2, s2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1361 (line in Coconut source)
                            return _coconut_tail_call_of(_coconut_where_go_0)(rest2, s2)  #1363 (line in Coconut source)

                    return _run(  #1361 (line in Coconut source)
                        connectResume(rest, func(_coconut_case_x_8, s)),  #1362 (line in Coconut source)
                        ((lambda _coconut_lambda_arg_0: ([(_coconut_where_go_0(rest2, s2)) for [rest2, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8))  #1363 (line in Coconut source)
                return _Return(s)  #1365 (line in Coconut source)


        else:  #1359 (line in Coconut source)
            @_coconut_tco  #1359 (line in Coconut source)
            @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #1359 (line in Coconut source)
            def _coconut_where_on_input_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1359 (line in Coconut source)

                _coconut_match_check_16 = False  # type: _coconut.bool  #1359 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1359 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1359 (line in Coconut source)
                if not _coconut_match_check_16:  #1361 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1361 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[0]  #1361 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_47, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1361 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Just, 'Just', 1)  # type: _coconut_matched_fields  #1361 (line in Coconut source)
                            if _coconut_match_temp_48 is not None:  #1361 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_48[0]  #1361 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1361 (line in Coconut source)
                                    _coconut_match_check_16 = True  #1361 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #1361 (line in Coconut source)
                                _coconut_match_check_16 = None  #1361 (line in Coconut source)
                                _coconut_match_left_out_11 = (_coconut_match_temp_47, Just, 'Just', 1, ())  #1361 (line in Coconut source)
                    if _coconut_match_check_16:  #1361 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1361 (line in Coconut source)

                        if TYPE_CHECKING:  #1361 (line in Coconut source)
                            _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(_coconut_where_go_0(rest2, s2)) for [rest2, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1363 (line in Coconut source)
                        else:  #1361 (line in Coconut source)
                            @_coconut_tco  #1361 (line in Coconut source)
                            @_coconut_match_params('1 _coconut_match_arg_0')  #1361 (line in Coconut source)
                            def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1361 (line in Coconut source)
                                if TYPE_CHECKING:  #1361 (line in Coconut source)
                                    _coconut_match_set_name_rest2 = _coconut.unmatched  #1361 (line in Coconut source)
                                    _coconut_match_set_name_s2 = _coconut.unmatched  #1361 (line in Coconut source)
                                    rest2 = _coconut.unmatched  #1363 (line in Coconut source)
                                    s2 = _coconut.unmatched  #1363 (line in Coconut source)
                                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1363 (line in Coconut source)

                                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1361 (line in Coconut source)
                                if not (_coconut_match_args_len == 1):  #1361 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def ((rest2, s2))', _coconut_match_args, _coconut_match_kwargs)  #1361 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut_match_args[0]  #1361 (line in Coconut source)
                                if not (((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_46, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_46) == 2)):  #1361 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def ((rest2, s2))', _coconut_match_args, _coconut_match_kwargs)  #1361 (line in Coconut source)
                                _coconut_match_set_name_rest2 = _coconut_match_temp_46[0]  #1361 (line in Coconut source)
                                _coconut_match_set_name_s2 = _coconut_match_temp_46[1]  #1361 (line in Coconut source)
                                if _coconut_match_kwargs:  #1361 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def ((rest2, s2))', _coconut_match_args, _coconut_match_kwargs)  #1361 (line in Coconut source)
                                rest2 = _coconut_match_set_name_rest2  #1361 (line in Coconut source)
                                s2 = _coconut_match_set_name_s2  #1361 (line in Coconut source)
                                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #1361 (line in Coconut source)
                                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((rest2, s2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1361 (line in Coconut source)
                                return _coconut_tail_call_of(_coconut_where_go_0)(rest2, s2)  #1363 (line in Coconut source)

                        return _coconut_tail_call_of(_run)(  #1361 (line in Coconut source)
                            connectResume(rest, func(x, s)),  #1362 (line in Coconut source)
                            ((lambda _coconut_lambda_arg_0: ([(_coconut_where_go_0(rest2, s2)) for [rest2, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8))  #1363 (line in Coconut source)

                if not _coconut_match_check_16:  #1365 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1365 (line in Coconut source)
                            _coconut_match_check_16 = True  #1365 (line in Coconut source)
                    if _coconut_match_check_16:  #1365 (line in Coconut source)

                        return _coconut_tail_call_of(_Return)(s)  #1365 (line in Coconut source)



                if not _coconut_match_check_16:  #1359 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_16 is None and _coconut_match_left_out_11)  #1359 (line in Coconut source)




        return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_6)  #1358 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"SealedConduitT": lambda: SealedConduitT, "T": lambda: T, "_C": lambda: _C})  #1357 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(sealConduitT(source), state)  #1356 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumS)  #1346 (line in Coconut source)


__all__ = [  #1368 (line in Coconut source)
    "yieldMany",  #1369 (line in Coconut source)
    "unfold",  #1370 (line in Coconut source)
    "enumFromTo",  #1371 (line in Coconut source)
    "iterate",  #1372 (line in Coconut source)
    "repeat",  #1373 (line in Coconut source)
    "replicate",  #1374 (line in Coconut source)
    "sourceLazy",  #1375 (line in Coconut source)
    "repeatM",  #1376 (line in Coconut source)
    "repeatWhileM",  #1377 (line in Coconut source)
    "replicateM",  #1378 (line in Coconut source)
    "sourceFile",  #1379 (line in Coconut source)
    "sourceFileBS",  #1380 (line in Coconut source)
    "sourceHandle",  #1381 (line in Coconut source)
    "sourceHandleUnsafe",  #1382 (line in Coconut source)
    "sourceIOHandle",  #1383 (line in Coconut source)
    "stdin",  #1384 (line in Coconut source)
    "withSourceFile",  #1385 (line in Coconut source)
    "sourceDirectory",  #1386 (line in Coconut source)
    "sourceDirectoryDeep",  #1387 (line in Coconut source)
    "sinkNull",  #1388 (line in Coconut source)
    "sinkList",  #1389 (line in Coconut source)
    "sinkVector",  #1390 (line in Coconut source)
    "sinkVectorN",  #1391 (line in Coconut source)
    "sinkLazy",  #1392 (line in Coconut source)
    "sinkLazyBuilder",  #1393 (line in Coconut source)
    "map",  #1394 (line in Coconut source)
    "mapE",  #1395 (line in Coconut source)
    "omapE",  #1396 (line in Coconut source)
    "concat",  #1397 (line in Coconut source)
    "concatMap",  #1398 (line in Coconut source)
    "concatMapE",  #1399 (line in Coconut source)
    "filter",  #1400 (line in Coconut source)
    "filterE",  #1401 (line in Coconut source)
    "mapM",  #1402 (line in Coconut source)
    "mapME",  #1403 (line in Coconut source)
    "omapME",  #1404 (line in Coconut source)
    "iterM",  #1405 (line in Coconut source)
    "concatMapM",  #1406 (line in Coconut source)
    "filterM",  #1407 (line in Coconut source)
    "filterME",  #1408 (line in Coconut source)
    "take",  #1409 (line in Coconut source)
    "takeE",  #1410 (line in Coconut source)
    "takeWhile",  #1411 (line in Coconut source)
    "takeWhileE",  #1412 (line in Coconut source)
    "takeExactly",  #1413 (line in Coconut source)
    "takeExactlyE",  #1414 (line in Coconut source)
    "takeExactlyUntilE",  #1415 (line in Coconut source)
    "line",  #1416 (line in Coconut source)
    "lineAscii",  #1417 (line in Coconut source)
    "mapWhile",  #1418 (line in Coconut source)
    "peekForever",  #1419 (line in Coconut source)
    "peekForeverE",  #1420 (line in Coconut source)
    "scanl",  #1421 (line in Coconut source)
    "scanlM",  #1422 (line in Coconut source)
    "mapAccumWhile",  #1423 (line in Coconut source)
    "mapAccumWhileM",  #1424 (line in Coconut source)
    "concatMapAccum",  #1425 (line in Coconut source)
    "concatMapAccumM",  #1426 (line in Coconut source)
    "intersperse",  #1427 (line in Coconut source)
    "slidingWindow",  #1428 (line in Coconut source)
    "conduitVector",  #1429 (line in Coconut source)
    "chunksOfE",  #1430 (line in Coconut source)
    "chunksOfExactlyE",  #1431 (line in Coconut source)
    "splitOnUnboundedE",  #1432 (line in Coconut source)
    "linesUnbounded",  #1433 (line in Coconut source)
    "linesUnboundedAscii",  #1434 (line in Coconut source)
    "unlines",  #1435 (line in Coconut source)
    "unlinesAscii",  #1436 (line in Coconut source)
    "encodeUtf8",  #1437 (line in Coconut source)
    "decodeUtf8",  #1438 (line in Coconut source)
    "decodeUtf8Lenient",  #1439 (line in Coconut source)
    "builderToByteString",  #1440 (line in Coconut source)
    "unsafeBuilderToByteString",  #1441 (line in Coconut source)
    "builderToByteStringFlush",  #1442 (line in Coconut source)
    "drop",  #1443 (line in Coconut source)
    "dropE",  #1444 (line in Coconut source)
    "dropWhile",  #1445 (line in Coconut source)
    "dropWhileE",  #1446 (line in Coconut source)
    "foldl",  #1447 (line in Coconut source)
    "foldlE",  #1448 (line in Coconut source)
    "foldl1",  #1449 (line in Coconut source)
    "fold",  #1450 (line in Coconut source)
    "foldE",  #1451 (line in Coconut source)
    "foldMap",  #1452 (line in Coconut source)
    "foldMapE",  #1453 (line in Coconut source)
    "foldWhile",  #1454 (line in Coconut source)
    "foldM",  #1455 (line in Coconut source)
    "foldME",  #1456 (line in Coconut source)
    "foldMapM",  #1457 (line in Coconut source)
    "foldMapME",  #1458 (line in Coconut source)
    "mapM_",  #1459 (line in Coconut source)
    "mapM_E",  #1460 (line in Coconut source)
    "length",  #1461 (line in Coconut source)
    "lengthE",  #1462 (line in Coconut source)
    "lengthIf",  #1463 (line in Coconut source)
    "lengthIfE",  #1464 (line in Coconut source)
    "sum",  #1465 (line in Coconut source)
    "sumE",  #1466 (line in Coconut source)
    "product",  #1467 (line in Coconut source)
    "productE",  #1468 (line in Coconut source)
    "maximum",  #1469 (line in Coconut source)
    "maximumE",  #1470 (line in Coconut source)
    "minimum",  #1471 (line in Coconut source)
    "minimumE",  #1472 (line in Coconut source)
    "last",  #1473 (line in Coconut source)
    "lastDef",  #1474 (line in Coconut source)
    "lastE",  #1475 (line in Coconut source)
    "asum",  #1476 (line in Coconut source)
    "find",  #1477 (line in Coconut source)
    "any",  #1478 (line in Coconut source)
    "anyE",  #1479 (line in Coconut source)
    "all",  #1480 (line in Coconut source)
    "allE",  #1481 (line in Coconut source)
    "and_",  #1482 (line in Coconut source)
    "andE",  #1483 (line in Coconut source)
    "or_",  #1484 (line in Coconut source)
    "orE",  #1485 (line in Coconut source)
    "elem",  #1486 (line in Coconut source)
    "elemE",  #1487 (line in Coconut source)
    "notElem",  #1488 (line in Coconut source)
    "notElemE",  #1489 (line in Coconut source)
    "awaitNonNull",  #1490 (line in Coconut source)
    "head",  #1491 (line in Coconut source)
    "headDef",  #1492 (line in Coconut source)
    "headE",  #1493 (line in Coconut source)
    "peek",  #1494 (line in Coconut source)
    "peekE",  #1495 (line in Coconut source)
    "null",  #1496 (line in Coconut source)
    "nullE",  #1497 (line in Coconut source)
    "sinkHandle",  #1498 (line in Coconut source)
    "sinkIOHandle",  #1499 (line in Coconut source)
    "sinkFile",  #1500 (line in Coconut source)
    "sinkFileBS",  #1501 (line in Coconut source)
    "sinkFileCautious",  #1502 (line in Coconut source)
    "sinkTempFile",  #1503 (line in Coconut source)
    "sinkSystemTempFile",  #1504 (line in Coconut source)
    "withSinkFile",  #1505 (line in Coconut source)
    "withSinkFileBuilder",  #1506 (line in Coconut source)
    "withSinkFileCautious",  #1507 (line in Coconut source)
    "sinkHandleBuilder",  #1508 (line in Coconut source)
    "sinkHandleFlush",  #1509 (line in Coconut source)
    "print",  #1510 (line in Coconut source)
    "stdout",  #1511 (line in Coconut source)
    "stderr",  #1512 (line in Coconut source)
    "mapAccumS"]  #1513 (line in Coconut source)
