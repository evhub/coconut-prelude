#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9261988f

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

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
from prelude.base.enum import enumFromTo as _enumFromTo  #22 (line in Coconut source)
from prelude.base.foldable import traverse  #23 (line in Coconut source)
from prelude.base.foldable import toList  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.io import unIO  #24 (line in Coconut source)
from prelude.base.io import print as _print  #24 (line in Coconut source)
from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import maybe  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.base.types import Either  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.Control.Exception import bracket  #26 (line in Coconut source)
from prelude.Control.Exception import catch  #26 (line in Coconut source)
from prelude.Control.Exception import finally_  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import control  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  #28 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #29 (line in Coconut source)
from prelude.Data.ByteString.Builder import hPutBuilder  #29 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #29 (line in Coconut source)
from prelude.Data.Text.Encoding import Some  #30 (line in Coconut source)
from prelude.Data.Text.Encoding import streamDecodeUtf8  #30 (line in Coconut source)
from prelude.Data.Text.Encoding import streamDecodeUtf8With  #30 (line in Coconut source)
from prelude.Data.Text.Encoding.Error import lenientDecode  #31 (line in Coconut source)
from prelude.System.Directory import doesDirectoryExist  #32 (line in Coconut source)
from prelude.System.Directory import doesFileExist  #32 (line in Coconut source)
from prelude.System.Directory import getTemporaryDirectory  #32 (line in Coconut source)
from prelude.System.Directory import listDirectory  #32 (line in Coconut source)
from prelude.System.Directory import pathIsSymbolicLink  #32 (line in Coconut source)
from prelude.System.Directory import removeFile  #32 (line in Coconut source)
from prelude.System.Directory import renameFile  #32 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #41 (line in Coconut source)
from prelude.System.FilePath import takeFileName  #41 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #41 (line in Coconut source)
from prelude.Data.Conduit import Chunk  #42 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #42 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #42 (line in Coconut source)
from prelude.Data.Conduit import Flush  #42 (line in Coconut source)
from prelude.Data.Conduit import Sink  #42 (line in Coconut source)
from prelude.Data.Conduit import Source  #42 (line in Coconut source)
from prelude.Data.Conduit import SealedConduitT  #42 (line in Coconut source)
from prelude.Data.Conduit import awaitForever  #42 (line in Coconut source)
from prelude.Data.Conduit import await_  #42 (line in Coconut source)
from prelude.Data.Conduit import bracketP  #42 (line in Coconut source)
from prelude.Data.Conduit import connectResume  #42 (line in Coconut source)
from prelude.Data.Conduit import fuse  #42 (line in Coconut source)
from prelude.Data.Conduit import leftover  #42 (line in Coconut source)
from prelude.Data.Conduit import sealConduitT  #42 (line in Coconut source)
from prelude.Data.Conduit import _Action  #42 (line in Coconut source)
from prelude.Data.Conduit import _await_with  #42 (line in Coconut source)
from prelude.Data.Conduit import _cells  #42 (line in Coconut source)
from prelude.Data.Conduit import _done  #42 (line in Coconut source)
from prelude.Data.Conduit import _in_order  #42 (line in Coconut source)
from prelude.Data.Conduit import _maybe_do  #42 (line in Coconut source)
from prelude.Data.Conduit import _Return  #42 (line in Coconut source)
from prelude.Data.Conduit import _Then  #42 (line in Coconut source)
from prelude.Data.Conduit import _Under  #42 (line in Coconut source)
from prelude.Data.Conduit import _Yield  #42 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    _C = _coconut.TypeAliasType("_C", 'ConduitT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _C = _coconut_type_alias('_C', 'ConduitT[T.Any, T.Any, T.Any]', _coconut.globals())  #69 (line in Coconut source)

#: a str, bytes, or list
if TYPE_CHECKING:  #71 (line in Coconut source)
    _Chunk = _coconut.TypeAliasType("_Chunk", 'T.Any')  # type: _coconut.typing.TypeAlias  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    _Chunk = _coconut_type_alias('_Chunk', 'T.Any', _coconut.globals())  #71 (line in Coconut source)


_chunkSize = 32752  #73 (line in Coconut source)

_none: Maybe[T.Any] = nothing  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _then(p: _C, rest: _coconut.typing.Callable[[], _C]) -> _C:  #78 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(p, _Then(lambda _: rest()))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _on_input(func: _coconut.typing.Callable[[T.Any], _C]) -> _C:  #81 (line in Coconut source)
    """func on the next input, if there is one."""  #82 (line in Coconut source)
    return _coconut_tail_call_of(_await_with)(_coconut_partial(_maybe_do, func))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_input)  #81 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _yield_chunk(x: _Chunk) -> _C:  #86 (line in Coconut source)
    if x:  #86 (line in Coconut source)
        return _coconut_tail_call_of(_Yield)(x)  #86 (line in Coconut source)
    return _done  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yield_chunk)  #86 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _leave(x: _Chunk) -> _C:  #89 (line in Coconut source)
    if x:  #89 (line in Coconut source)
        return _coconut_tail_call_of(leftover)(x)  #89 (line in Coconut source)
    return _done  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leave)  #89 (line in Coconut source)


def _run_length(pred: _coconut.typing.Callable[[T.Any], bool], x: _Chunk) -> int:  #92 (line in Coconut source)
    """How many elements at the start of x pred holds for."""  #93 (line in Coconut source)
    return next((i for i, y in enumerate(x) if not pred(y)), len(x))  #94 (line in Coconut source)


# Sources:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_length)  #92 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def yieldMany(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> Source[_coconut_typevar_A_0]:  #100 (line in Coconut source)
    """
    yieldMany :: (Monad m, MonoFoldable mono) => mono -> ConduitT i (Element mono) m ()
    -- each element of any iterable, which can be infinite
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_in_order)(_Yield, toList(xs))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yieldMany)  #100 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def unfold(func: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0])]], state: _coconut_typevar_B_0) -> Source[_coconut_typevar_A_1]:  #108 (line in Coconut source)
    """
    unfold :: Monad m => (b -> Maybe (a, b)) -> b -> ConduitT i a m ()
    """  #111 (line in Coconut source)
    _coconut_match_to_0 = func(state)  #112 (line in Coconut source)
    _coconut_match_check_0 = False  #112 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
        _coconut_match_set_name_new_state = _coconut_sentinel  #112 (line in Coconut source)
        x = _coconut_sentinel  #112 (line in Coconut source)
        new_state = _coconut_sentinel  #112 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #112 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #112 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #112 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #112 (line in Coconut source)
                _coconut_match_set_name_new_state = _coconut_match_temp_1[1]  #112 (line in Coconut source)
                _coconut_match_check_0 = True  #112 (line in Coconut source)
    if _coconut_match_check_0:  #112 (line in Coconut source)
        x = _coconut_match_set_name_x  #112 (line in Coconut source)
        new_state = _coconut_match_set_name_new_state  #112 (line in Coconut source)
    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #112 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Just((x, new_state)) in func(state):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
    if _coconut_match_check_0:  #112 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_Yield(x), lambda: unfold(func, new_state))  #113 (line in Coconut source)
    return _done  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #108 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def enumFromTo(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> Source[_coconut_typevar_A_2]:  #117 (line in Coconut source)
    """
    enumFromTo :: (Monad m, Enum a, Ord a) => a -> a -> ConduitT i a m ()
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(yieldMany)(_enumFromTo(x, y))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromTo)  #117 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_A_3], x: _coconut_typevar_A_3) -> Source[_coconut_typevar_A_3]:  #124 (line in Coconut source)
    """
    iterate :: Monad m => (a -> a) -> a -> ConduitT i a m ()
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_Yield(x), lambda: iterate(func, func(x)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #124 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def repeat(x: _coconut_typevar_A_4) -> Source[_coconut_typevar_A_4]:  #131 (line in Coconut source)
    """
    repeat :: Monad m => a -> ConduitT i a m ()
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_Yield(x), lambda: repeat(x))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #131 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def replicate(n: int, x: _coconut_typevar_A_5) -> Source[_coconut_typevar_A_5]:  #138 (line in Coconut source)
    """
    replicate :: Monad m => Int -> a -> ConduitT i a m ()
    """  #141 (line in Coconut source)
    if n > 0:  #142 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_Yield(x), lambda: replicate(n - 1, x))  #142 (line in Coconut source)
    return _done  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #138 (line in Coconut source)


sourceLazy = yieldMany  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def repeatM(m: T.Any) -> Source[T.Any]:  #148 (line in Coconut source)
    """
    repeatM :: Monad m => m a -> ConduitT i a m ()
    -- the results of running m again and again
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(repeatWhileM)(m, const(True))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatM)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def repeatWhileM(m: T.Any, pred: _coconut.typing.Callable[[T.Any], bool]) -> Source[T.Any]:  #156 (line in Coconut source)
    """
    repeatWhileM :: Monad m => m a -> (a -> Bool) -> ConduitT i a m ()
    -- repeatM, until pred is False for a result, which isn't yielded
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_run)(m, lambda x: _then(_Yield(x), lambda: repeatWhileM(m, pred)) if pred(x) else _done)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatWhileM)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _run(m: T.Any, func: _coconut.typing.Callable[[T.Any], _C]) -> _C:  #164 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(_Action(m), _Then(func))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #164 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def replicateM(n: int, m: T.Any) -> Source[T.Any]:  #167 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> ConduitT i a m ()
    """  #170 (line in Coconut source)
    if n > 0:  #171 (line in Coconut source)
        return _coconut_tail_call_of(_run)(m, lambda x: _then(_Yield(x), lambda: replicateM(n - 1, m)))  #171 (line in Coconut source)
    return _done  #171 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #167 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def sourceFile(path: str) -> Source[bytes]:  #177 (line in Coconut source)
    """
    sourceFile :: MonadResource m => FilePath -> ConduitT i ByteString m ()
    -- the contents of a file, in chunks; run it with runConduitRes
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(sourceIOHandle)(_IO.openBinaryFile(path, _IO.ReadMode()))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceFile)  #177 (line in Coconut source)


sourceFileBS = sourceFile  #185 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def sourceHandle(handle: T.Any) -> Source[bytes]:  #188 (line in Coconut source)
    """
    sourceHandle :: MonadIO m => Handle -> ConduitT i ByteString m ()
    -- (doesn't close the handle)
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(repeatWhileM)(liftIO(_B.hGetSome(handle, _chunkSize)), bool)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceHandle)  #188 (line in Coconut source)


sourceHandleUnsafe = sourceHandle  #196 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def sourceIOHandle(open: IO[T.Any]) -> Source[bytes]:  #199 (line in Coconut source)
    """
    sourceIOHandle :: MonadResource m => IO Handle -> ConduitT i ByteString m ()
    -- opens a handle when it's needed, and closes it as soon as it isn't
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(bracketP)(open, _IO.hClose, sourceHandle)  #204 (line in Coconut source)


#: stdin :: MonadIO m => ConduitT i ByteString m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceIOHandle)  #199 (line in Coconut source)


stdin: Source[bytes] = sourceHandle(_IO.stdin)  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def withSourceFile(path: str, use: _coconut.typing.Callable[[Source[bytes]], T.Any]) -> T.Any:  #211 (line in Coconut source)
    """
    withSourceFile :: (MonadUnliftIO m, MonadIO n) => FilePath -> (ConduitM i ByteString n () -> m a) -> m a
    -- sourceFile, without a ResourceT
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: _IO.withBinaryFile(path, _IO.ReadMode(), _coconut_base_compose(sourceHandle, (use, 0, False), (run, 0, False))))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSourceFile)  #211 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def sourceDirectory(path: str) -> Source[str]:  #219 (line in Coconut source)
    """
    sourceDirectory :: MonadResource m => FilePath -> ConduitT i FilePath m ()
    -- the paths of what's in a directory, files and directories alike
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(_run)(liftIO(listDirectory(path)), lambda names: yieldMany([(_coconut_op_U3c_U2f_U3e)(path, name) for name in names]))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceDirectory)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def sourceDirectoryDeep(followSymlinks: bool, path: str) -> Source[str]:  #227 (line in Coconut source)
    """
    sourceDirectoryDeep :: MonadResource m => Bool -> FilePath -> ConduitT i FilePath m ()
    -- the paths of all of the files in a directory and the ones inside of it
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(sourceDirectory(path), awaitForever(_coconut_partial(_deeper, followSymlinks)))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceDirectoryDeep)  #227 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _deeper(followSymlinks: bool, path: str) -> _C:  #235 (line in Coconut source)
    if TYPE_CHECKING:  #237 (line in Coconut source)
        @_coconut_tco  #237 (line in Coconut source)
        def _coconut_where_found_0(kind: (_coconut.typing.Tuple[bool, bool, bool])) -> _C:  #237 (line in Coconut source)

            if _coconut.isinstance(kind, _coconut.abc.Sequence) and _coconut.len(kind) == 3 and _coconut.bool():  #239 (line in Coconut source)
                _coconut_case_item_0 = kind[0]  # pyright: ignore[reportGeneralTypeIssues]  #239 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.bool) and _coconut_case_item_0 is True  #239 (line in Coconut source)
                return _Yield(path)  #239 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.abc.Sequence) and _coconut.len(kind) == 3 and _coconut.bool():  #240 (line in Coconut source)
                _coconut_case_item_1 = kind[1]  # pyright: ignore[reportGeneralTypeIssues]  #240 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, _coconut.bool) and _coconut_case_item_1 is True  #240 (line in Coconut source)
                link = kind[2]  # pyright: ignore[reportGeneralTypeIssues]  #240 (line in Coconut source)
                return _done if link and not followSymlinks else sourceDirectoryDeep(followSymlinks, path)  #240 (line in Coconut source)
            return _done  #241 (line in Coconut source)


    else:  #237 (line in Coconut source)
        @_coconut_tco  #237 (line in Coconut source)
        @_coconut_match_params('1 kind', {"kind": '(_coconut.typing.Tuple[bool, bool, bool])', "return": '_C'}, closure={"_coconut": lambda: _coconut, "bool": lambda: bool, "_C": lambda: _C})  #238 (line in Coconut source)
        def _coconut_where_found_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #237 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
            if not _coconut_match_check_1:  #239 (line in Coconut source)
                if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #239 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 3) and (_coconut_match_temp_2[0] is True):  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_1 = True  #239 (line in Coconut source)
                if _coconut_match_check_1:  #239 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #239 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def found:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)

                    return _coconut_tail_call_of(_Yield)(path)  #239 (line in Coconut source)

            if not _coconut_match_check_1:  #240 (line in Coconut source)
                if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #240 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 3) and (_coconut_match_temp_3[1] is True):  #240 (line in Coconut source)
                        _coconut_match_set_name_link = _coconut_match_temp_3[2]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_1 = True  #240 (line in Coconut source)
                if _coconut_match_check_1:  #240 (line in Coconut source)
                    link = _coconut_match_set_name_link  #240 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #240 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def found:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #240 (line in Coconut source)

                    if link and not followSymlinks:  #240 (line in Coconut source)
                        return _done  #240 (line in Coconut source)
                    return _coconut_tail_call_of(sourceDirectoryDeep)(followSymlinks, path)  #240 (line in Coconut source)

            if not _coconut_match_check_1:  #241 (line in Coconut source)
                if _coconut_match_args_len == 1:  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                        _coconut_match_check_1 = True  #241 (line in Coconut source)
                if _coconut_match_check_1:  #241 (line in Coconut source)

                    return _done  #241 (line in Coconut source)



            if _coconut_match_check_1 is False:  #237 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def found:', _coconut_match_args, _coconut_match_kwargs)  #237 (line in Coconut source)




    return _coconut_tail_call_of(_run)(liftIO(_kind(path)), _coconut_where_found_0)  #236 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deeper)  #235 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _kind(path: str) -> IO[(_coconut.typing.Tuple[bool, bool, bool])]:  #244 (line in Coconut source)
    """Whether path is a file, a directory, and a symbolic link."""  #245 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (unIO(doesFileExist(path)), unIO(doesDirectoryExist(path)), unIO(pathIsSymbolicLink(path))))  #246 (line in Coconut source)


# Sinks that gather all of the input:

#: sinkNull :: Monad m => ConduitT a o m ()
#: -- reads everything that's left, and ignores it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind)  #244 (line in Coconut source)


sinkNull: Sink[T.Any, Unit] = awaitForever(const(_done))  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _gather(func: _coconut.typing.Callable[[T.Any], T.Any], most: float, gathered: T.Any) -> _C:  #256 (line in Coconut source)
    """func on a list of the next inputs, given a linked list of the last ones."""  #257 (line in Coconut source)
    if most <= 0:  #258 (line in Coconut source)
        return _coconut_tail_call_of(_Return)(func(list(reversed(_cells(gathered)))))  #259 (line in Coconut source)
    if TYPE_CHECKING:  #261 (line in Coconut source)
        @_coconut_tco  #261 (line in Coconut source)
        def _coconut_where_on_input_0(x: Maybe[T.Any]) -> _C:  #261 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #263 (line in Coconut source)
                _coconut_case_x_0 = _coconut.fields_of(Just)(x)[0]  #263 (line in Coconut source)
                return _gather(func, most - 1, (_coconut_case_x_0, gathered))  #263 (line in Coconut source)
            return _gather(func, 0, gathered)  #264 (line in Coconut source)


#: sinkList :: Monad m => ConduitT a o m [a]
    else:  #261 (line in Coconut source)
        @_coconut_tco  #261 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #262 (line in Coconut source)
        def _coconut_where_on_input_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #261 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #261 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #261 (line in Coconut source)
            if not _coconut_match_check_2:  #263 (line in Coconut source)
                if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #263 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Just):  #263 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #263 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #263 (line in Coconut source)
                            if not _coconut_match_kwargs:  #263 (line in Coconut source)
                                _coconut_match_check_2 = True  #263 (line in Coconut source)
                if _coconut_match_check_2:  #263 (line in Coconut source)
                    x = _coconut_match_set_name_x  #263 (line in Coconut source)

                    return _coconut_tail_call_of(_gather)(func, most - 1, (x, gathered))  #263 (line in Coconut source)

            if not _coconut_match_check_2:  #264 (line in Coconut source)
                if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_2 = True  #264 (line in Coconut source)
                if _coconut_match_check_2:  #264 (line in Coconut source)

                    return _coconut_tail_call_of(_gather)(func, 0, gathered)  #264 (line in Coconut source)




            if _coconut_match_check_2 is False:  #261 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input:', _coconut_match_args, _coconut_match_kwargs)  #261 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_0)  #260 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gather)  #256 (line in Coconut source)


sinkList: Sink[T.Any, T.List[T.Any]] = _gather(ident, float("inf"), ())  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)

#: sinkVector :: (Vector v a, PrimMonad m) => ConduitT a o m (v a)
#: -- (vectors are tuples)
sinkVector: Sink[T.Any, (...)] = _gather(tuple, float("inf"), ())  #272 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #272 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def sinkVectorN(size: int) -> Sink[T.Any, (...)]:  #275 (line in Coconut source)
    """
    sinkVectorN :: (Vector v a, PrimMonad m) => Int -> ConduitT a o m (v a)
    -- a vector of size inputs at most
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(_gather)(tuple, size, ())  #280 (line in Coconut source)


#: sinkLazy :: (Monad m, LazySequence lazy strict) => ConduitT strict o m lazy
#: -- all of the chunks as one (or mempty if there aren't any)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkVectorN)  #275 (line in Coconut source)


sinkLazy: Sink[_Chunk, _Chunk] = _gather(mconcat, float("inf"), ())  #285 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #285 (line in Coconut source)

#: sinkLazyBuilder :: Monad m => ConduitT Builder o m LazyByteString
sinkLazyBuilder: Sink[Builder, bytes] = _gather(  #288 (line in Coconut source)
    lambda builders: toLazyByteString(reduce(mappend, builders, Builder.__mempty__())), float("inf"), ())  #289 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals()  #288 (line in Coconut source)
    , _coconut.globals())  #289 (line in Coconut source)


# Conduits that change each input:


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #296 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #296 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_1]) -> Conduit[_coconut_typevar_A_6, _coconut_typevar_B_1]:  #296 (line in Coconut source)
    """
    map :: Monad m => (a -> b) -> ConduitT a b m ()
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(_coconut_base_compose(func, (_Yield, 0, False)))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #296 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def mapE(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_Chunk, _Chunk]:  #303 (line in Coconut source)
    """
    mapE :: (Monad m, Functor f) => (a -> b) -> ConduitT (f a) (f b) m ()
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(map)(_coconut_partial(fmap, func))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapE)  #303 (line in Coconut source)


omapE = mapE  #310 (line in Coconut source)


#: concat :: (Monad m, MonoFoldable mono) => ConduitT mono (Element mono) m ()
#: -- yields each element of the inputs
concat: Conduit[_Chunk, T.Any] = awaitForever(yieldMany)  #315 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def concatMap(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Iterable[_coconut_typevar_B_2]]) -> Conduit[_coconut_typevar_A_7, _coconut_typevar_B_2]:  #318 (line in Coconut source)
    """
    concatMap :: (Monad m, MonoFoldable mono) => (a -> mono) -> ConduitT a (Element mono) m ()
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(_coconut_base_compose(func, (yieldMany, 0, False)))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def concatMapE(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_Chunk, T.Any]:  #325 (line in Coconut source)
    """
    concatMapE :: (Monad m, MonoFoldable mono, Monoid w) => (Element mono -> w) -> ConduitT mono w m ()
    -- yields what func gives for all of the elements of a chunk, combined
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(map)(lambda chunk: mconcat([func(x) for x in chunk]))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapE)  #325 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_8], bool]) -> Conduit[_coconut_typevar_A_8, _coconut_typevar_A_8]:  #333 (line in Coconut source)
    """
    filter :: Monad m => (a -> Bool) -> ConduitT a a m ()
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _Yield(x) if pred(x) else _done)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #333 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def filterE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Conduit[_Chunk, _Chunk]:  #340 (line in Coconut source)
    """
    filterE :: (IsSequence seq, Monad m) => (Element seq -> Bool) -> ConduitT seq seq m ()
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(map)(_coconut_partial(_filtered, pred))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterE)  #340 (line in Coconut source)


if TYPE_CHECKING:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    def _filtered(pred: _coconut.typing.Callable[[T.Any], bool], chunk: _Chunk) -> _Chunk:  #347 (line in Coconut source)

        if _coconut.isinstance(chunk, str):  #349 (line in Coconut source)
            _coconut_case_chunk_0 = chunk  #349 (line in Coconut source)
            return "".join([c for c in _coconut_case_chunk_0 if pred(c)])  #349 (line in Coconut source)
        return type(chunk)([x for x in chunk if pred(x)])  #350 (line in Coconut source)


else:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    @_coconut_match_params('0 pred, chunk', {"pred": '_coconut.typing.Callable[[T.Any], bool]', "chunk": '_Chunk', "return": '_Chunk'})  #348 (line in Coconut source)
    def _filtered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #347 (line in Coconut source)
        if not _coconut_match_check_3:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #349 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #349 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #349 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_6  #349 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, str):  #349 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_7  #349 (line in Coconut source)
                    if not _coconut_match_kwargs:  #349 (line in Coconut source)
                        _coconut_match_check_3 = True  #349 (line in Coconut source)
            if _coconut_match_check_3:  #349 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #349 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #349 (line in Coconut source)

                return "".join([c for c in chunk if pred(c)])  #349 (line in Coconut source)

        if not _coconut_match_check_3:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #350 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #350 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_8  #350 (line in Coconut source)
                _coconut_match_set_name_chunk = _coconut_match_temp_9  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_3 = True  #350 (line in Coconut source)
            if _coconut_match_check_3:  #350 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #350 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #350 (line in Coconut source)

                return _coconut_tail_call_of(type(chunk))([x for x in chunk if pred(x)])  #350 (line in Coconut source)



        if _coconut_match_check_3 is False:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filtered:', _coconut_match_args, _coconut_match_kwargs)  #347 (line in Coconut source)




@_coconut_tco  #353 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, T.Any]:  #353 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> ConduitT a b m ()
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _run(func(x), _Yield))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #353 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def mapME(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_Chunk, _Chunk]:  #360 (line in Coconut source)
    """
    mapME :: (Monad m, Traversable f) => (a -> m b) -> ConduitT (f a) (f b) m ()
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(_coconut_partial(traverse, func))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapME)  #360 (line in Coconut source)


omapME = mapME  #367 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def iterM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, T.Any]:  #370 (line in Coconut source)
    """
    iterM :: Monad m => (a -> m ()) -> ConduitT a a m ()
    -- runs an action on each input as it passes through
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _run(func(x), lambda _: _Yield(x)))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterM)  #370 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def concatMapM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, T.Any]:  #378 (line in Coconut source)
    """
    concatMapM :: (Monad m, MonoFoldable mono) => (a -> m mono) -> ConduitT a (Element mono) m ()
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _run(func(x), yieldMany))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapM)  #378 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def filterM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, T.Any]:  #385 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> ConduitT a a m ()
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _run(func(x), lambda keep: _Yield(x) if keep else _done))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #385 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def filterME(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_Chunk, _Chunk]:  #392 (line in Coconut source)
    """
    filterME :: (Monad m, IsSequence seq) => (Element seq -> m Bool) -> ConduitT seq seq m ()
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda chunk: _run(traverse(func, list(chunk)), lambda keeps: _Yield(_kept(chunk, keeps))))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterME)  #392 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def _kept(chunk: _Chunk, keeps: T.Any) -> _Chunk:  #399 (line in Coconut source)
    kept = [chunk[i:i + 1] for i, keep in enumerate(keeps) if keep]  #400 (line in Coconut source)
# (the empty slice gives an empty chunk of the same type)
    if (isinstance)(chunk, (list, tuple)):  #402 (line in Coconut source)
        return reduce((_coconut.operator.add), kept, chunk[:0])  #402 (line in Coconut source)
    return _coconut_tail_call_of(chunk[:0].join)(kept)  #402 (line in Coconut source)


# Conduits that take some of the inputs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept)  #399 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def take(n: int) -> Conduit[T.Any, T.Any]:  #408 (line in Coconut source)
    """
    take :: Monad m => Int -> ConduitT a a m ()
    -- passes on n inputs at most. If downstream finishes first, the rest of
    --  them aren't read; see takeExactly.
    """  #413 (line in Coconut source)
    if n > 0:  #414 (line in Coconut source)
        return _coconut_tail_call_of(_on_input)(lambda x: _then(_Yield(x), lambda: take(n - 1)))  #414 (line in Coconut source)
    return _done  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #408 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def takeE(n: int) -> Conduit[_Chunk, _Chunk]:  #417 (line in Coconut source)
    """
    takeE :: (Monad m, IsSequence seq) => Index seq -> ConduitT seq seq m ()
    -- chunks with n elements in all, at most
    """  #421 (line in Coconut source)
    if n > 0:  #424 (line in Coconut source)
        return _coconut_tail_call_of(_on_input)(lambda x: (  #422 (line in Coconut source)
            _then(_yield_chunk(x[:n]), lambda: _then(_leave(x[n:]), lambda: takeE(n - len(x))))))  #423 (line in Coconut source)
    return _done  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeE)  #417 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #427 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_9], bool]) -> Conduit[_coconut_typevar_A_9, _coconut_typevar_A_9]:  #427 (line in Coconut source)
    """
    takeWhile :: Monad m => (a -> Bool) -> ConduitT a a m ()
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: _then(_Yield(x), lambda: takeWhile(pred)) if pred(x) else leftover(x))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #427 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def takeWhileE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Conduit[_Chunk, _Chunk]:  #434 (line in Coconut source)
    """
    takeWhileE :: (Monad m, IsSequence seq) => (Element seq -> Bool) -> ConduitT seq seq m ()
    """  #437 (line in Coconut source)
    @_coconut_tco  #438 (line in Coconut source)
    def _coconut_where_go_on_0(x):  #439 (line in Coconut source)
        n = _run_length(pred, x)  #440 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_yield_chunk(x[:n]), lambda: leftover(x[n:]) if n < len(x) else takeWhileE(pred))  #441 (line in Coconut source)



    return _coconut_tail_call_of(_on_input)(_coconut_where_go_on_0)  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileE)  #434 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def _exactly(taken: _C, inner: _C) -> _C:  #444 (line in Coconut source)
    """inner on what taken passes on, all of which is read even if inner finishes first."""  #445 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(taken, _Under(inner, _Then(lambda result: _then(sinkNull, lambda: _Return(result)))))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #444 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #449 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def takeExactly(n: int, inner: ConduitT[_coconut_typevar_A_10, _coconut_typevar_B_3, _coconut_typevar_R_0]) -> ConduitT[_coconut_typevar_A_10, _coconut_typevar_B_3, _coconut_typevar_R_0]:  #449 (line in Coconut source)
    """
    takeExactly :: Monad m => Int -> ConduitT a b m r -> ConduitT a b m r
    -- runs inner on the next n inputs, all of which are read, even if inner
    --  finishes before the last one
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(_exactly)(take(n), inner)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExactly)  #449 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #458 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #458 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def takeExactlyE(n: int, inner: ConduitT[_Chunk, _coconut_typevar_B_4, _coconut_typevar_R_1]) -> ConduitT[_Chunk, _coconut_typevar_B_4, _coconut_typevar_R_1]:  #458 (line in Coconut source)
    """
    takeExactlyE :: (Monad m, IsSequence a) => Index a -> ConduitT a b m r -> ConduitT a b m r
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of(_exactly)(takeE(n), inner)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExactlyE)  #458 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #465 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #465 (line in Coconut source)

@_coconut_tco  #465 (line in Coconut source)
def takeExactlyUntilE(pred: _coconut.typing.Callable[[T.Any], bool], inner: ConduitT[_Chunk, _coconut_typevar_B_5, _coconut_typevar_R_2]) -> ConduitT[_Chunk, _coconut_typevar_B_5, _coconut_typevar_R_2]:  #465 (line in Coconut source)
    """
    takeExactlyUntilE :: (Monad m, IsSequence seq) => (Element seq -> Bool) -> ConduitT seq o m r -> ConduitT seq o m r
    -- runs inner on everything before the first element that pred holds for,
    --  which is read, but isn't given to inner
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(_exactly)(_until(pred), inner)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExactlyUntilE)  #465 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def _until(pred: _coconut.typing.Callable[[T.Any], bool]) -> Conduit[_Chunk, _Chunk]:  #474 (line in Coconut source)
    @_coconut_tco  #475 (line in Coconut source)
    def _coconut_where_go_on_1(x):  #476 (line in Coconut source)
        n = _run_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), x)  #477 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_yield_chunk(x[:n]), lambda: _leave(x[n + 1:]) if n < len(x) else _until(pred))  #478 (line in Coconut source)



    return _coconut_tail_call_of(_on_input)(_coconut_where_go_on_1)  #475 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until)  #474 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #481 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #481 (line in Coconut source)

@_coconut_tco  #481 (line in Coconut source)
def line(inner: ConduitT[str, _coconut_typevar_B_6, _coconut_typevar_R_3]) -> ConduitT[str, _coconut_typevar_B_6, _coconut_typevar_R_3]:  #481 (line in Coconut source)
    """
    line :: (Monad m, IsSequence seq, Element seq ~ Char) => ConduitT seq o m r -> ConduitT seq o m r
    -- runs inner on the rest of a line (without the newline), all of which is read
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(takeExactlyUntilE)((_coconut_complex_partial(_coconut.operator.eq, {1: "\n"}, 2, ())), inner)  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line)  #481 (line in Coconut source)


_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #489 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #489 (line in Coconut source)

@_coconut_tco  #489 (line in Coconut source)
def lineAscii(inner: ConduitT[bytes, _coconut_typevar_B_7, _coconut_typevar_R_4]) -> ConduitT[bytes, _coconut_typevar_B_7, _coconut_typevar_R_4]:  #489 (line in Coconut source)
    """
    lineAscii :: (Monad m, IsSequence seq, Element seq ~ Word8) => ConduitT seq o m r -> ConduitT seq o m r
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(takeExactlyUntilE)((_coconut_complex_partial(_coconut.operator.eq, {1: 10}, 2, ())), inner)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineAscii)  #489 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #496 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #496 (line in Coconut source)

@_coconut_tco  #496 (line in Coconut source)
def mapWhile(func: _coconut.typing.Callable[[_coconut_typevar_A_11], Maybe[_coconut_typevar_B_8]]) -> Conduit[_coconut_typevar_A_11, _coconut_typevar_B_8]:  #496 (line in Coconut source)
    """
    mapWhile :: Monad m => (a -> Maybe b) -> ConduitT a b m ()
    -- until func gives Nothing for an input, which is put back
    """  #500 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    def _coconut_where_go_on_2(x: T.Any) -> _C:  #502 (line in Coconut source)
        _coconut_case_match_to_0 = func(x)  #503 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #504 (line in Coconut source)
        if TYPE_CHECKING:  #504 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #504 (line in Coconut source)
            y = _coconut_sentinel  #504 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #504 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #504 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #504 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_10[0]  #504 (line in Coconut source)
                _coconut_case_match_check_0 = True  #504 (line in Coconut source)
        if _coconut_case_match_check_0:  #504 (line in Coconut source)
            y = _coconut_match_set_name_y  #504 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #504 (line in Coconut source)
            return _coconut_tail_call_of(_then)(_Yield(y), lambda: mapWhile(func))  #505 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #506 (line in Coconut source)
            return _coconut_tail_call_of(leftover)(x)  #507 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_on_2, None, lambda: {"T": lambda: T, "_C": lambda: _C})  #502 (line in Coconut source)


    return _coconut_tail_call_of(_on_input)(_coconut_where_go_on_2)  #501 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWhile)  #496 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #510 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #510 (line in Coconut source)

@_coconut_tco  #510 (line in Coconut source)
def peekForever(inner: ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, Unit]) -> Conduit[_coconut_typevar_I_0, _coconut_typevar_O_0]:  #510 (line in Coconut source)
    """
    peekForever :: Monad m => ConduitT i o m () -> ConduitT i o m ()
    -- runs inner again and again until the input ends
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: _then(leftover(x), lambda: _then(inner, lambda: peekForever(inner))))  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekForever)  #510 (line in Coconut source)


_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #518 (line in Coconut source)

@_coconut_tco  #518 (line in Coconut source)
def peekForeverE(inner: ConduitT[_Chunk, _coconut_typevar_O_1, Unit]) -> Conduit[_Chunk, _coconut_typevar_O_1]:  #518 (line in Coconut source)
    """
    peekForeverE :: (Monad m, MonoFoldable i) => ConduitT i o m () -> ConduitT i o m ()
    -- peekForever, but ignores empty chunks
    """  #522 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: (  #523 (line in Coconut source)
        _then(leftover(x), lambda: _then(inner, lambda: peekForeverE(inner))) if x else peekForeverE(inner)))  #524 (line in Coconut source)


# Conduits with a state:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekForeverE)  #518 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #531 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #531 (line in Coconut source)

@_coconut_tco  #531 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_B_9], _coconut_typevar_A_12], acc: _coconut_typevar_A_12) -> Conduit[_coconut_typevar_B_9, _coconut_typevar_A_12]:  #531 (line in Coconut source)
    """
    scanl :: Monad m => (a -> b -> a) -> a -> ConduitT b a m ()
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_Yield(acc), lambda: _on_input(lambda x: scanl(func, func(acc, x))))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #531 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def scanlM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any) -> Conduit[T.Any, T.Any]:  #538 (line in Coconut source)
    """
    scanlM :: Monad m => (a -> b -> m a) -> a -> ConduitT b a m ()
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_Yield(acc), lambda: _on_input(lambda x: _run(func(acc, x), _coconut_partial(scanlM, func))))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanlM)  #538 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def mapAccumWhile(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], state: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #545 (line in Coconut source)
    """
    mapAccumWhile :: Monad m => (a -> s -> Either s (s, b)) -> s -> ConduitT a b m s
    -- func(x, state) gives Right((new state, output)), or Left(the last state)
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(mapAccumWhileM)(lambda x, s: pure(func(x, s)), state)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWhile)  #545 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def mapAccumWhileM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], state: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #553 (line in Coconut source)
    """
    mapAccumWhileM :: Monad m => (a -> s -> m (Either s (s, b))) -> s -> ConduitT a b m s
    """  #556 (line in Coconut source)
    if TYPE_CHECKING:  #558 (line in Coconut source)
        @_coconut_tco  #558 (line in Coconut source)
        def _coconut_where_on_input_1(x: Maybe[T.Any]) -> _C:  #558 (line in Coconut source)

            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #560 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #560 (line in Coconut source)
                _coconut_case_x_1 = _coconut.fields_of(Just)(x)[0]  #560 (line in Coconut source)
                return _run(func(_coconut_case_x_1, state), _coconut_where_go_on_3)  #560 (line in Coconut source)
            return _Return(state)  #561 (line in Coconut source)

    else:  #558 (line in Coconut source)
        @_coconut_tco  #558 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #559 (line in Coconut source)
        def _coconut_where_on_input_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #558 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #558 (line in Coconut source)
            if not _coconut_match_check_4:  #560 (line in Coconut source)
                if _coconut_match_args_len == 1:  #560 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #560 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Just):  #560 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #560 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #560 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_12[0]  #560 (line in Coconut source)
                            if not _coconut_match_kwargs:  #560 (line in Coconut source)
                                _coconut_match_check_4 = True  #560 (line in Coconut source)
                if _coconut_match_check_4:  #560 (line in Coconut source)
                    x = _coconut_match_set_name_x  #560 (line in Coconut source)

                    return _coconut_tail_call_of(_run)(func(x, state), _coconut_where_go_on_3)  #560 (line in Coconut source)

            if not _coconut_match_check_4:  #561 (line in Coconut source)
                if _coconut_match_args_len == 1:  #561 (line in Coconut source)
                    if not _coconut_match_kwargs:  #561 (line in Coconut source)
                        _coconut_match_check_4 = True  #561 (line in Coconut source)
                if _coconut_match_check_4:  #561 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(state)  #561 (line in Coconut source)


            if _coconut_match_check_4 is False:  #558 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input:', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)




    if TYPE_CHECKING:  #563 (line in Coconut source)
        @_coconut_tco  #563 (line in Coconut source)
        def _coconut_where_go_on_3(result: Either[T.Any, T.Any]) -> _C:  #563 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #563 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #563 (line in Coconut source)
                    pass  #563 (line in Coconut source)
                elif _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #563 (line in Coconut source)
                    _coconut.match_unhandled(result)  #563 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(result)[0]  #563 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #563 (line in Coconut source)
                        pass  #563 (line in Coconut source)
                    else:  #563 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #563 (line in Coconut source)
                else:  #563 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #563 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #565 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #566 (line in Coconut source)
            if _coconut.isinstance(result, Right) and _coconut.bool():  #565 (line in Coconut source)
                _coconut_case_item_2 = _coconut.fields_of(Right)(result)[0]  #565 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #565 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_2) == 2  #565 (line in Coconut source)
                new_state = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #565 (line in Coconut source)
                y = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #565 (line in Coconut source)
                return _then(_Yield(y), lambda: mapAccumWhileM(func, new_state))  #565 (line in Coconut source)
            if _coconut.isinstance(result, Left):  #566 (line in Coconut source)
                last_state = _coconut.fields_of(Left)(result)[0]  #566 (line in Coconut source)
                return _Return(last_state)  #566 (line in Coconut source)


            raise _coconut.NotImplementedError  #563 (line in Coconut source)
    else:  #563 (line in Coconut source)
        @_coconut_tco  #563 (line in Coconut source)
        @_coconut_match_params('1 result', {"result": 'Either[T.Any, T.Any]', "return": '_C'}, closure={"Either": lambda: Either, "T": lambda: T, "_C": lambda: _C})  #564 (line in Coconut source)
        def _coconut_where_go_on_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #563 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #563 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #563 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #563 (line in Coconut source)
            if not _coconut_match_check_5:  #565 (line in Coconut source)
                if _coconut_match_args_len == 1:  #565 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #565 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Right):  #565 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Right, 'Right', 1)  # type: _coconut_matched_fields  #565 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #565 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #565 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #565 (line in Coconut source)
                                _coconut_match_set_name_new_state = _coconut_match_temp_15[0]  #565 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_15[1]  #565 (line in Coconut source)
                                if not _coconut_match_kwargs:  #565 (line in Coconut source)
                                    _coconut_match_check_5 = True  #565 (line in Coconut source)
                if _coconut_match_check_5:  #565 (line in Coconut source)
                    new_state = _coconut_match_set_name_new_state  #565 (line in Coconut source)
                    y = _coconut_match_set_name_y  #565 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #565 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def go_on:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #565 (line in Coconut source)

                    return _coconut_tail_call_of(_then)(_Yield(y), lambda: mapAccumWhileM(func, new_state))  #565 (line in Coconut source)

            if not _coconut_match_check_5:  #566 (line in Coconut source)
                if _coconut_match_args_len == 1:  #566 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #566 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Left):  #566 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #566 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #566 (line in Coconut source)
                            _coconut_match_set_name_last_state = _coconut_match_temp_17[0]  #566 (line in Coconut source)
                            if not _coconut_match_kwargs:  #566 (line in Coconut source)
                                _coconut_match_check_5 = True  #566 (line in Coconut source)
                if _coconut_match_check_5:  #566 (line in Coconut source)
                    last_state = _coconut_match_set_name_last_state  #566 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(last_state)  #566 (line in Coconut source)



            if _coconut_match_check_5 is False:  #563 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on:', _coconut_match_args, _coconut_match_kwargs)  #563 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_1)  #557 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWhileM)  #553 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def concatMapAccum(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], state: T.Any) -> Conduit[T.Any, T.Any]:  #569 (line in Coconut source)
    """
    concatMapAccum :: Monad m => (a -> accum -> (accum, [b])) -> accum -> ConduitT a b m ()
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(concatMapAccumM)(lambda x, s: pure(func(x, s)), state)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapAccum)  #569 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def concatMapAccumM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], state: T.Any) -> Conduit[T.Any, T.Any]:  #576 (line in Coconut source)
    """
    concatMapAccumM :: Monad m => (a -> accum -> m (accum, [b])) -> accum -> ConduitT a b m ()
    """  #579 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #580 (line in Coconut source)
        if TYPE_CHECKING:  #580 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #580 (line in Coconut source)
        else:  #580 (line in Coconut source)
            try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #580 (line in Coconut source)
            except _coconut.NameError: pass  #580 (line in Coconut source)
        if TYPE_CHECKING:  #580 (line in Coconut source)
            _coconut_lambda_0 = (  #581 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #580 (line in Coconut source)
                _then(yieldMany(ys), lambda: concatMapAccumM(func, new_state)))) for  #581 (line in Coconut source)
                [new_state, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #580 (line in Coconut source)
        else:  #580 (line in Coconut source)
            @_coconut_tco  #580 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #580 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #580 (line in Coconut source)
                _coconut_match_check_6 = False  #580 (line in Coconut source)
                if TYPE_CHECKING:  #580 (line in Coconut source)
                    _coconut_match_set_name_new_state = _coconut_sentinel  #580 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_sentinel  #580 (line in Coconut source)
                    new_state = _coconut_sentinel  #580 (line in Coconut source)
                    ys = _coconut_sentinel  #580 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #581 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #580 (line in Coconut source)
                if _coconut_match_args_len == 1:  #580 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #580 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2):  #580 (line in Coconut source)
                        _coconut_match_set_name_new_state = _coconut_match_temp_18[0]  #580 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_18[1]  #580 (line in Coconut source)
                        if not _coconut_match_kwargs:  #580 (line in Coconut source)
                            _coconut_match_check_6 = True  #580 (line in Coconut source)
                if _coconut_match_check_6:  #580 (line in Coconut source)
                    new_state = _coconut_match_set_name_new_state  #580 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #580 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #580 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_on_input(x => _run(func(x, state), def ((new_state, ys)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #580 (line in Coconut source)
                if _coconut_match_check_6 is False:  #580 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_on_input(x => _run(func(x, state), def ((new_state, ys)) => (', _coconut_match_args, _coconut_match_kwargs)  #580 (line in Coconut source)
                return _coconut_tail_call_of(_then)(yieldMany(ys), lambda: concatMapAccumM(func, new_state))  #581 (line in Coconut source)

        return _coconut_lambda_0  #580 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: _run(func(x, state), ((lambda _coconut_lambda_arg_0: ([((  #580 (line in Coconut source)
        _then(yieldMany(ys), lambda: concatMapAccumM(func, new_state)))) for  #581 (line in Coconut source)
        [new_state, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapAccumM)  #576 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #585 (line in Coconut source)

@_coconut_tco  #585 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_13) -> Conduit[_coconut_typevar_A_13, _coconut_typevar_A_13]:  #585 (line in Coconut source)
    """
    intersperse :: Monad m => a -> ConduitT a a m ()
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: _then(_Yield(x), lambda: concatMap(lambda y: [sep, y])))  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #585 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def slidingWindow(size: int) -> Conduit[T.Any, T.List[T.Any]]:  #592 (line in Coconut source)
    """
    slidingWindow :: (Monad m, IsSequence seq, Element seq ~ a) => Int -> ConduitT a seq m ()
    -- each size inputs in a row: slidingWindow(2) makes 1, 2, 3 into [1, 2],
    --  [2, 3]. If there aren't that many, it yields what there is.
    """  #597 (line in Coconut source)
    return _coconut_tail_call_of(_filling_window)(max(size, 1), [])  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindow)  #592 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def _filling_window(missing: int, window: T.List[T.Any]) -> _C:  #601 (line in Coconut source)
    if missing == 0:  #602 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_Yield(window), lambda: _on_input(lambda x: _filling_window(0, window[1:] + [x,])))  #603 (line in Coconut source)
    if TYPE_CHECKING:  #605 (line in Coconut source)
        @_coconut_tco  #605 (line in Coconut source)
        def _coconut_where_on_input_2(x: Maybe[T.Any]) -> _C:  #605 (line in Coconut source)

            _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #607 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #607 (line in Coconut source)
                _coconut_case_x_2 = _coconut.fields_of(Just)(x)[0]  #607 (line in Coconut source)
                return _filling_window(missing - 1, window + [_coconut_case_x_2,])  #607 (line in Coconut source)
            return _Yield(window)  #608 (line in Coconut source)


# Conduits that divide the input up differently:


    else:  #605 (line in Coconut source)
        @_coconut_tco  #605 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #606 (line in Coconut source)
        def _coconut_where_on_input_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #605 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #605 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #605 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #605 (line in Coconut source)
            if not _coconut_match_check_7:  #607 (line in Coconut source)
                if _coconut_match_args_len == 1:  #607 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #607 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Just):  #607 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  # type: _coconut_matched_fields  #607 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #607 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #607 (line in Coconut source)
                            if not _coconut_match_kwargs:  #607 (line in Coconut source)
                                _coconut_match_check_7 = True  #607 (line in Coconut source)
                if _coconut_match_check_7:  #607 (line in Coconut source)
                    x = _coconut_match_set_name_x  #607 (line in Coconut source)

                    return _coconut_tail_call_of(_filling_window)(missing - 1, window + [x,])  #607 (line in Coconut source)

            if not _coconut_match_check_7:  #608 (line in Coconut source)
                if _coconut_match_args_len == 1:  #608 (line in Coconut source)
                    if not _coconut_match_kwargs:  #608 (line in Coconut source)
                        _coconut_match_check_7 = True  #608 (line in Coconut source)
                if _coconut_match_check_7:  #608 (line in Coconut source)

                    return _coconut_tail_call_of(_Yield)(window)  #608 (line in Coconut source)






            if _coconut_match_check_7 is False:  #605 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input:', _coconut_match_args, _coconut_match_kwargs)  #605 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_2)  #604 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filling_window)  #601 (line in Coconut source)


@_coconut_tco  #614 (line in Coconut source)
def conduitVector(size: int) -> Conduit[T.Any, (...)]:  #614 (line in Coconut source)
    """
    conduitVector :: (Vector v a, PrimMonad m) => Int -> ConduitT a (v a) m ()
    -- vectors (which are tuples) of size inputs, and then one of what's left
    """  #618 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(sinkVectorN(size), _Then(lambda v: _then(_Yield(v), lambda: conduitVector(size)) if v else _done))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conduitVector)  #614 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def chunksOfE(size: int) -> Conduit[_Chunk, _Chunk]:  #622 (line in Coconut source)
    """
    chunksOfE :: (Monad m, IsSequence seq) => Index seq -> ConduitT seq seq m ()
    -- chunks of size elements, and then one of what's left
    """  #626 (line in Coconut source)
    return _coconut_tail_call_of(_then)(chunksOfExactlyE(size), lambda: _on_input(_Yield))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOfE)  #622 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def chunksOfExactlyE(size: int) -> Conduit[_Chunk, _Chunk]:  #630 (line in Coconut source)
    """
    chunksOfExactlyE :: (Monad m, IsSequence seq) => Index seq -> ConduitT seq seq m ()
    -- chunks of size elements. If there are fewer than that at the end,
    --  they're put back.
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: _chunking(size, x) if x else chunksOfExactlyE(size))  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOfExactlyE)  #630 (line in Coconut source)


@_coconut_tco  #639 (line in Coconut source)
def _chunking(size: int, x: _Chunk) -> _C:  #639 (line in Coconut source)
    if len(x) >= size:  #640 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_Yield(x[:size]), lambda: _chunking(size, x[size:]))  #641 (line in Coconut source)
    if not x:  #642 (line in Coconut source)
        return _coconut_tail_call_of(chunksOfExactlyE)(size)  #643 (line in Coconut source)
    return _coconut_tail_call_of(_collecting)(size, len(x), (x, ()))  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunking)  #639 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def _collecting(size: int, found: int, pieces: T.Any) -> _C:  #647 (line in Coconut source)
    if TYPE_CHECKING:  #649 (line in Coconut source)
        @_coconut_tco  #649 (line in Coconut source)
        def _coconut_where_on_input_3(x: Maybe[T.Any]) -> _C:  #649 (line in Coconut source)

            _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #651 (line in Coconut source)
            _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #652 (line in Coconut source)
            _coconut_case_item_3 = x  #651 (line in Coconut source)
            if _coconut.bool():  #651 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, Just)  #651 (line in Coconut source)
                _coconut_case_x_3 = _coconut.fields_of(Just)(_coconut_case_item_3)[0]  #651 (line in Coconut source)
                if found + len(_coconut_case_x_3) < size:  #651 (line in Coconut source)
                    return _collecting(size, found + len(_coconut_case_x_3), (_coconut_case_x_3, pieces))  #651 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #652 (line in Coconut source)
                _coconut_case_x_4 = _coconut.fields_of(Just)(x)[0]  #652 (line in Coconut source)
                return _chunking(size, _joined((_coconut_case_x_4, pieces)))  #652 (line in Coconut source)
            return leftover(_joined(pieces))  #653 (line in Coconut source)


    else:  #649 (line in Coconut source)
        @_coconut_tco  #649 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #650 (line in Coconut source)
        def _coconut_where_on_input_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #649 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #649 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #649 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #649 (line in Coconut source)
            if not _coconut_match_check_8:  #651 (line in Coconut source)
                if _coconut_match_args_len == 1:  #651 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #651 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Just):  #651 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1)  # type: _coconut_matched_fields  #651 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #651 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #651 (line in Coconut source)
                            if not _coconut_match_kwargs:  #651 (line in Coconut source)
                                _coconut_match_check_8 = True  #651 (line in Coconut source)
                if _coconut_match_check_8:  #651 (line in Coconut source)
                    x = _coconut_match_set_name_x  #651 (line in Coconut source)
                    if found + len(x) < size:  #651 (line in Coconut source)

                        return _coconut_tail_call_of(_collecting)(size, found + len(x), (x, pieces))  #651 (line in Coconut source)
                    else:  #651 (line in Coconut source)
                        _coconut_match_check_8 = False  #651 (line in Coconut source)

            if not _coconut_match_check_8:  #652 (line in Coconut source)
                if _coconut_match_args_len == 1:  #652 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #652 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, Just):  #652 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #652 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #652 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #652 (line in Coconut source)
                            if not _coconut_match_kwargs:  #652 (line in Coconut source)
                                _coconut_match_check_8 = True  #652 (line in Coconut source)
                if _coconut_match_check_8:  #652 (line in Coconut source)
                    x = _coconut_match_set_name_x  #652 (line in Coconut source)

                    return _coconut_tail_call_of(_chunking)(size, _joined((x, pieces)))  #652 (line in Coconut source)

            if not _coconut_match_check_8:  #653 (line in Coconut source)
                if _coconut_match_args_len == 1:  #653 (line in Coconut source)
                    if not _coconut_match_kwargs:  #653 (line in Coconut source)
                        _coconut_match_check_8 = True  #653 (line in Coconut source)
                if _coconut_match_check_8:  #653 (line in Coconut source)

                    return _coconut_tail_call_of(leftover)(_joined(pieces))  #653 (line in Coconut source)



            if _coconut_match_check_8 is False:  #649 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input:', _coconut_match_args, _coconut_match_kwargs)  #649 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_3)  #648 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collecting)  #647 (line in Coconut source)


@_coconut_tco  #656 (line in Coconut source)
def _joined(pieces: T.Any) -> _Chunk:  #656 (line in Coconut source)
    """The chunks in a linked list, with the last one first, as one chunk."""  #657 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)(list(reversed(_cells(pieces))))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #656 (line in Coconut source)


@_coconut_tco  #661 (line in Coconut source)
def splitOnUnboundedE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Conduit[_Chunk, _Chunk]:  #661 (line in Coconut source)
    """
    splitOnUnboundedE :: (Monad m, IsSequence seq) => (Element seq -> Bool) -> ConduitT seq seq m ()
    -- what's between the elements that pred holds for, however long that is
    --  (so don't use it on input that you don't trust)
    """  #666 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(_coconut_partial(_splitting, pred, ()))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOnUnboundedE)  #661 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def _splitting(pred: _coconut.typing.Callable[[T.Any], bool], pieces: T.Any, x: _Chunk) -> _C:  #670 (line in Coconut source)
    n = _run_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), x)  #671 (line in Coconut source)
    if n < len(x):  #672 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_Yield(_joined((x[:n], pieces))), lambda: _splitting(pred, (), x[n + 1:]))  #673 (line in Coconut source)
    if TYPE_CHECKING:  #675 (line in Coconut source)
        @_coconut_tco  #675 (line in Coconut source)
        def _coconut_where_on_input_4(more: Maybe[T.Any]) -> _C:  #675 (line in Coconut source)

            _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #677 (line in Coconut source)
            if _coconut.isinstance(more, Just):  #677 (line in Coconut source)
                _coconut_case_more_0 = _coconut.fields_of(Just)(more)[0]  #677 (line in Coconut source)
                return _splitting(pred, (x, pieces), _coconut_case_more_0)  #677 (line in Coconut source)
            return _yield_chunk(_joined((x, pieces)))  #678 (line in Coconut source)


#: linesUnbounded :: (Monad m, IsSequence seq, Element seq ~ Char) => ConduitT seq seq m ()
#: -- the lines of some text, without their newlines
    else:  #675 (line in Coconut source)
        @_coconut_tco  #675 (line in Coconut source)
        @_coconut_match_params('1 more', {"more": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #676 (line in Coconut source)
        def _coconut_where_on_input_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #675 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #675 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #675 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #675 (line in Coconut source)
            if not _coconut_match_check_9:  #677 (line in Coconut source)
                if _coconut_match_args_len == 1:  #677 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #677 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Just):  #677 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1)  # type: _coconut_matched_fields  #677 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #677 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_26[0]  #677 (line in Coconut source)
                            if not _coconut_match_kwargs:  #677 (line in Coconut source)
                                _coconut_match_check_9 = True  #677 (line in Coconut source)
                if _coconut_match_check_9:  #677 (line in Coconut source)
                    more = _coconut_match_set_name_more  #677 (line in Coconut source)

                    return _coconut_tail_call_of(_splitting)(pred, (x, pieces), more)  #677 (line in Coconut source)

            if not _coconut_match_check_9:  #678 (line in Coconut source)
                if _coconut_match_args_len == 1:  #678 (line in Coconut source)
                    if not _coconut_match_kwargs:  #678 (line in Coconut source)
                        _coconut_match_check_9 = True  #678 (line in Coconut source)
                if _coconut_match_check_9:  #678 (line in Coconut source)

                    return _coconut_tail_call_of(_yield_chunk)(_joined((x, pieces)))  #678 (line in Coconut source)





            if _coconut_match_check_9 is False:  #675 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input:', _coconut_match_args, _coconut_match_kwargs)  #675 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_4)  #674 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_splitting)  #670 (line in Coconut source)


linesUnbounded: Conduit[str, str] = splitOnUnboundedE((_coconut_complex_partial(_coconut.operator.eq, {1: "\n"}, 2, ())))  #683 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #683 (line in Coconut source)

#: linesUnboundedAscii :: (Monad m, IsSequence seq, Element seq ~ Word8) => ConduitT seq seq m ()
linesUnboundedAscii: Conduit[bytes, bytes] = splitOnUnboundedE((_coconut_complex_partial(_coconut.operator.eq, {1: 10}, 2, ())))  #686 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #686 (line in Coconut source)

#: unlines :: (Monad m, IsSequence seq, Element seq ~ Char) => ConduitT seq seq m ()
#: -- adds a newline to the end of each input
unlines: Conduit[str, str] = map((_coconut_complex_partial(_coconut.operator.add, {1: "\n"}, 2, ())))  #690 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #690 (line in Coconut source)

#: unlinesAscii :: (Monad m, IsSequence seq, Element seq ~ Word8) => ConduitT seq seq m ()
unlinesAscii: Conduit[bytes, bytes] = map((_coconut_complex_partial(_coconut.operator.add, {1: b"\n"}, 2, ())))  #693 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #693 (line in Coconut source)


# Text and builders:


#: encodeUtf8 :: (Monad m, Utf8 text binary) => ConduitT text binary m ()
encodeUtf8: Conduit[str, bytes] = map(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")))  #700 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #700 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def _decoding(decode: _coconut.typing.Callable[[bytes], Some]) -> Conduit[bytes, str]:  #703 (line in Coconut source)
    if TYPE_CHECKING:  #705 (line in Coconut source)
        @_coconut_tco  #705 (line in Coconut source)
        def _coconut_where_on_input_5(x: Maybe[T.Any]) -> _C:  #705 (line in Coconut source)

            _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #707 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #707 (line in Coconut source)
                bs = _coconut.fields_of(Just)(x)[0]  #707 (line in Coconut source)
                @_coconut_tco  #708 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #708 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #708 (line in Coconut source)
                    _coconut_match_check_10 = False  #708 (line in Coconut source)
                    if TYPE_CHECKING:  #708 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #708 (line in Coconut source)
                        _coconut_match_set_name_go_on = _coconut_sentinel  #708 (line in Coconut source)
                        t = _coconut_sentinel  #708 (line in Coconut source)
                        go_on = _coconut_sentinel  #708 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #708 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #708 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #708 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[0]  #708 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_27, Some):  #708 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Some, 'Some', 3)  # type: _coconut_matched_fields  #708 (line in Coconut source)
                            if _coconut_match_temp_28 is not None:  #708 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_28[0]  #708 (line in Coconut source)
                                _coconut_match_set_name_go_on = _coconut_match_temp_28[2]  #708 (line in Coconut source)
                                if not _coconut_match_kwargs:  #708 (line in Coconut source)
                                    _coconut_match_check_10 = True  #708 (line in Coconut source)
                    if _coconut_match_check_10:  #708 (line in Coconut source)
                        t = _coconut_match_set_name_t  #708 (line in Coconut source)
                        go_on = _coconut_match_set_name_go_on  #708 (line in Coconut source)
                    if _coconut_match_check_10 is False:  #708 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(Just(bs)) = decode(bs) |> (def (Some(t, _, go_on)) => _then(_yield_chunk(t), () => _decoding(go_on)))', _coconut_match_args, _coconut_match_kwargs)  #708 (line in Coconut source)
                    return _coconut_tail_call_of(_then)(_yield_chunk(t), lambda: _decoding(go_on))  #708 (line in Coconut source)

                return ((_coconut_lambda_1))(decode(bs))  #707 (line in Coconut source)
            @_coconut_tco  #708 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #708 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #708 (line in Coconut source)
                _coconut_match_check_11 = False  #708 (line in Coconut source)
                if TYPE_CHECKING:  #708 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #708 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #708 (line in Coconut source)
                    t = _coconut_sentinel  #708 (line in Coconut source)
                    rest = _coconut_sentinel  #708 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #708 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #708 (line in Coconut source)
                if _coconut_match_args_len == 1:  #708 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #708 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, Some):  #708 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Some, 'Some', 3)  # type: _coconut_matched_fields  #708 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #708 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_30[0]  #708 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_30[1]  #708 (line in Coconut source)
                            if not _coconut_match_kwargs:  #708 (line in Coconut source)
                                _coconut_match_check_11 = True  #708 (line in Coconut source)
                if _coconut_match_check_11:  #708 (line in Coconut source)
                    t = _coconut_match_set_name_t  #708 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #708 (line in Coconut source)
                if _coconut_match_check_11 is False:  #708 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(_) = decode(b"") |> (def (Some(t, rest, _)) => _then(_yield_chunk(t), () => _yield_chunk("\\ufffd" * len(rest))))', _coconut_match_args, _coconut_match_kwargs)  #708 (line in Coconut source)
                return _coconut_tail_call_of(_then)(_yield_chunk(t), lambda: _yield_chunk("\ufffd" * len(rest)))  #708 (line in Coconut source)

            return ((_coconut_lambda_2))(decode(b""))  #708 (line in Coconut source)


#: decodeUtf8 :: MonadThrow m => ConduitT ByteString Text m ()
#: -- a character can be divided between chunks; invalid bytes raise an exception
    else:  #705 (line in Coconut source)
        @_coconut_tco  #705 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #706 (line in Coconut source)
        def _coconut_where_on_input_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #705 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #705 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #705 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #705 (line in Coconut source)
            if not _coconut_match_check_12:  #707 (line in Coconut source)
                if _coconut_match_args_len == 1:  #707 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #707 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Just):  #707 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #707 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #707 (line in Coconut source)
                            _coconut_match_set_name_bs = _coconut_match_temp_32[0]  #707 (line in Coconut source)
                            if not _coconut_match_kwargs:  #707 (line in Coconut source)
                                _coconut_match_check_12 = True  #707 (line in Coconut source)
                if _coconut_match_check_12:  #707 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #707 (line in Coconut source)

                    @_coconut_tco  #708 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #708 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #708 (line in Coconut source)
                        _coconut_match_check_10 = False  #708 (line in Coconut source)
                        if TYPE_CHECKING:  #708 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_sentinel  #708 (line in Coconut source)
                            _coconut_match_set_name_go_on = _coconut_sentinel  #708 (line in Coconut source)
                            t = _coconut_sentinel  #708 (line in Coconut source)
                            go_on = _coconut_sentinel  #708 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #708 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #708 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #708 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_args[0]  #708 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_27, Some):  #708 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Some, 'Some', 3)  # type: _coconut_matched_fields  #708 (line in Coconut source)
                                if _coconut_match_temp_28 is not None:  #708 (line in Coconut source)
                                    _coconut_match_set_name_t = _coconut_match_temp_28[0]  #708 (line in Coconut source)
                                    _coconut_match_set_name_go_on = _coconut_match_temp_28[2]  #708 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #708 (line in Coconut source)
                                        _coconut_match_check_10 = True  #708 (line in Coconut source)
                        if _coconut_match_check_10:  #708 (line in Coconut source)
                            t = _coconut_match_set_name_t  #708 (line in Coconut source)
                            go_on = _coconut_match_set_name_go_on  #708 (line in Coconut source)
                        if _coconut_match_check_10 is False:  #708 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(Just(bs)) = decode(bs) |> (def (Some(t, _, go_on)) => _then(_yield_chunk(t), () => _decoding(go_on)))', _coconut_match_args, _coconut_match_kwargs)  #708 (line in Coconut source)
                        return _coconut_tail_call_of(_then)(_yield_chunk(t), lambda: _decoding(go_on))  #708 (line in Coconut source)

                    return _coconut_tail_call_of(((_coconut_lambda_1)))(decode(bs))  #707 (line in Coconut source)

            if not _coconut_match_check_12:  #708 (line in Coconut source)
                if _coconut_match_args_len == 1:  #708 (line in Coconut source)
                    if not _coconut_match_kwargs:  #708 (line in Coconut source)
                        _coconut_match_check_12 = True  #708 (line in Coconut source)
                if _coconut_match_check_12:  #708 (line in Coconut source)

                    @_coconut_tco  #709 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #709 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #709 (line in Coconut source)
                        _coconut_match_check_11 = False  #709 (line in Coconut source)
                        if TYPE_CHECKING:  #709 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_sentinel  #709 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_sentinel  #709 (line in Coconut source)
                            t = _coconut_sentinel  #709 (line in Coconut source)
                            rest = _coconut_sentinel  #709 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #709 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #709 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #709 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_args[0]  #709 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_29, Some):  #709 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Some, 'Some', 3)  # type: _coconut_matched_fields  #709 (line in Coconut source)
                                if _coconut_match_temp_30 is not None:  #709 (line in Coconut source)
                                    _coconut_match_set_name_t = _coconut_match_temp_30[0]  #709 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_30[1]  #709 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #709 (line in Coconut source)
                                        _coconut_match_check_11 = True  #709 (line in Coconut source)
                        if _coconut_match_check_11:  #709 (line in Coconut source)
                            t = _coconut_match_set_name_t  #709 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #709 (line in Coconut source)
                        if _coconut_match_check_11 is False:  #709 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(_) = decode(b"") |> (def (Some(t, rest, _)) => _then(_yield_chunk(t), () => _yield_chunk("\\ufffd" * len(rest))))', _coconut_match_args, _coconut_match_kwargs)  #709 (line in Coconut source)
                        return _coconut_tail_call_of(_then)(_yield_chunk(t), lambda: _yield_chunk("\ufffd" * len(rest)))  #709 (line in Coconut source)

                    return _coconut_tail_call_of(((_coconut_lambda_2)))(decode(b""))  #708 (line in Coconut source)





            if _coconut_match_check_12 is False:  #705 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input:', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_5)  #704 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoding)  #703 (line in Coconut source)


decodeUtf8: Conduit[bytes, str] = _decoding(streamDecodeUtf8)  #713 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #713 (line in Coconut source)

#: decodeUtf8Lenient :: Monad m => ConduitT ByteString Text m ()
#: -- invalid bytes become U+FFFD
decodeUtf8Lenient: Conduit[bytes, str] = _decoding(_coconut_partial(streamDecodeUtf8With, lenientDecode))  #717 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #717 (line in Coconut source)


#: builderToByteString :: PrimMonad m => ConduitT Builder ByteString m ()
#: -- (the empty ones are left out)
builderToByteString: Conduit[Builder, bytes] = awaitForever(_coconut_base_compose(toLazyByteString, (_yield_chunk, 0, False)))  #722 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #722 (line in Coconut source)
unsafeBuilderToByteString = builderToByteString  #723 (line in Coconut source)


if TYPE_CHECKING:  #726 (line in Coconut source)
    @_coconut_tco  #726 (line in Coconut source)
    def _flushed(x: Flush[Builder]) -> _C:  #726 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #728 (line in Coconut source)
        if _coconut.isinstance(x, Chunk):  #728 (line in Coconut source)
            builder = _coconut.fields_of(Chunk)(x)[0]  #728 (line in Coconut source)
            return ((lambda chunks: fuse(_yield_chunk(toLazyByteString(builder)), chunks)))(map(Chunk))  #728 (line in Coconut source)
        flush = x  #729 (line in Coconut source)
        return _Yield(flush)  #729 (line in Coconut source)


#: builderToByteStringFlush :: PrimMonad m => ConduitT (Flush Builder) (Flush ByteString) m ()
else:  #726 (line in Coconut source)
    @_coconut_tco  #726 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Flush[Builder]', "return": '_C'})  #727 (line in Coconut source)
    def _flushed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #726 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #726 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #726 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #726 (line in Coconut source)
        if not _coconut_match_check_13:  #728 (line in Coconut source)
            if _coconut_match_args_len == 1:  #728 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #728 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Chunk):  #728 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #728 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #728 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_34[0]  #728 (line in Coconut source)
                        if not _coconut_match_kwargs:  #728 (line in Coconut source)
                            _coconut_match_check_13 = True  #728 (line in Coconut source)
            if _coconut_match_check_13:  #728 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #728 (line in Coconut source)

                return _coconut_tail_call_of(((lambda chunks: fuse(_yield_chunk(toLazyByteString(builder)), chunks))))(map(Chunk))  #728 (line in Coconut source)

        if not _coconut_match_check_13:  #729 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("flush" in _coconut_match_kwargs)):  #729 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flush")  #729 (line in Coconut source)
                _coconut_match_set_name_flush = _coconut_match_temp_35  #729 (line in Coconut source)
                if not _coconut_match_kwargs:  #729 (line in Coconut source)
                    _coconut_match_check_13 = True  #729 (line in Coconut source)
            if _coconut_match_check_13:  #729 (line in Coconut source)
                flush = _coconut_match_set_name_flush  #729 (line in Coconut source)

                return _coconut_tail_call_of(_Yield)(flush)  #729 (line in Coconut source)




        if _coconut_match_check_13 is False:  #726 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flushed:', _coconut_match_args, _coconut_match_kwargs)  #726 (line in Coconut source)




builderToByteStringFlush: Conduit[Flush[Builder], Flush[bytes]] = awaitForever(_flushed)  #733 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #733 (line in Coconut source)


# Sinks that skip:


@_coconut_tco  #739 (line in Coconut source)
def drop(n: int) -> Sink[T.Any, Unit]:  #739 (line in Coconut source)
    """
    drop :: Monad m => Int -> ConduitT a o m ()
    -- skips n inputs. It doesn't yield the others, so use it with bind:
    --  drop(2) *> sinkList, not drop(2) .| sinkList
    """  #744 (line in Coconut source)
    if n > 0:  #745 (line in Coconut source)
        return _coconut_tail_call_of(_on_input)(lambda _: drop(n - 1))  #745 (line in Coconut source)
    return _done  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #739 (line in Coconut source)


@_coconut_tco  #748 (line in Coconut source)
def dropE(n: int) -> Sink[_Chunk, Unit]:  #748 (line in Coconut source)
    """
    dropE :: (Monad m, IsSequence seq) => Index seq -> ConduitT seq o m ()
    """  #751 (line in Coconut source)
    if n > 0:  #752 (line in Coconut source)
        return _coconut_tail_call_of(_on_input)(lambda x: _then(_leave(x[n:]), lambda: dropE(n - len(x))))  #752 (line in Coconut source)
    return _done  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropE)  #748 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #755 (line in Coconut source)

@_coconut_tco  #755 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool]) -> Sink[_coconut_typevar_A_14, Unit]:  #755 (line in Coconut source)
    """
    dropWhile :: Monad m => (a -> Bool) -> ConduitT a o m ()
    """  #758 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: dropWhile(pred) if pred(x) else leftover(x))  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #755 (line in Coconut source)


@_coconut_tco  #762 (line in Coconut source)
def dropWhileE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[_Chunk, Unit]:  #762 (line in Coconut source)
    """
    dropWhileE :: (Monad m, IsSequence seq) => (Element seq -> Bool) -> ConduitT seq o m ()
    """  #765 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: leftover(x[_run_length(pred, x):]) if _run_length(pred, x) < len(x) else dropWhileE(pred))  #766 (line in Coconut source)


# Sinks that fold:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileE)  #762 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #772 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #772 (line in Coconut source)

@_coconut_tco  #772 (line in Coconut source)
def foldl(func: _coconut.typing.Callable[[_coconut_typevar_B_10, _coconut_typevar_A_15], _coconut_typevar_B_10], acc: _coconut_typevar_B_10) -> Sink[_coconut_typevar_A_15, _coconut_typevar_B_10]:  #772 (line in Coconut source)
    """
    foldl :: Monad m => (a -> b -> a) -> a -> ConduitT b o m a
    """  #775 (line in Coconut source)
    if TYPE_CHECKING:  #777 (line in Coconut source)
        @_coconut_tco  #777 (line in Coconut source)
        def _coconut_where_go_on_4(x: Maybe[T.Any]) -> _C:  #777 (line in Coconut source)

            _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #779 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #779 (line in Coconut source)
                _coconut_case_x_5 = _coconut.fields_of(Just)(x)[0]  #779 (line in Coconut source)
                return foldl(func, func(acc, _coconut_case_x_5))  #779 (line in Coconut source)
            return _Return(acc)  #780 (line in Coconut source)


    else:  #777 (line in Coconut source)
        @_coconut_tco  #777 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #778 (line in Coconut source)
        def _coconut_where_go_on_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #777 (line in Coconut source)

            _coconut_match_check_14 = False  # type: _coconut.bool  #777 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #777 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #777 (line in Coconut source)
            if not _coconut_match_check_14:  #779 (line in Coconut source)
                if _coconut_match_args_len == 1:  #779 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #779 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Just):  #779 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #779 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #779 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_37[0]  #779 (line in Coconut source)
                            if not _coconut_match_kwargs:  #779 (line in Coconut source)
                                _coconut_match_check_14 = True  #779 (line in Coconut source)
                if _coconut_match_check_14:  #779 (line in Coconut source)
                    x = _coconut_match_set_name_x  #779 (line in Coconut source)

                    return _coconut_tail_call_of(foldl)(func, func(acc, x))  #779 (line in Coconut source)

            if not _coconut_match_check_14:  #780 (line in Coconut source)
                if _coconut_match_args_len == 1:  #780 (line in Coconut source)
                    if not _coconut_match_kwargs:  #780 (line in Coconut source)
                        _coconut_match_check_14 = True  #780 (line in Coconut source)
                if _coconut_match_check_14:  #780 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(acc)  #780 (line in Coconut source)



            if _coconut_match_check_14 is False:  #777 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on:', _coconut_match_args, _coconut_match_kwargs)  #777 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_4)  #776 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #772 (line in Coconut source)


@_coconut_tco  #783 (line in Coconut source)
def foldlE(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any) -> Sink[_Chunk, T.Any]:  #783 (line in Coconut source)
    """
    foldlE :: (Monad m, MonoFoldable mono) => (a -> Element mono -> a) -> a -> ConduitT mono o m a
    """  #786 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda acc2, x: reduce(func, x, acc2), acc)  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlE)  #783 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #790 (line in Coconut source)

@_coconut_tco  #790 (line in Coconut source)
def foldl1(func: _coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_A_16], _coconut_typevar_A_16]) -> Sink[_coconut_typevar_A_16, Maybe[_coconut_typevar_A_16]]:  #790 (line in Coconut source)
    """
    foldl1 :: Monad m => (a -> a -> a) -> ConduitT a o m (Maybe a)
    """  #793 (line in Coconut source)
    @_coconut_tco  #794 (line in Coconut source)
    def _coconut_lambda_3(acc: Maybe[_coconut_typevar_A_16], x: _coconut_typevar_A_16):  #794 (line in Coconut source)
        if (isinstance)(acc, Just):  #794 (line in Coconut source)
            return _coconut_tail_call_of(Just)(func(acc.x, x))  #794 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #794 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_A_16": lambda: _coconut_typevar_A_16})  #794 (line in Coconut source)



    return _coconut_tail_call_of(foldl)((_coconut_lambda_3), _none)  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #790 (line in Coconut source)


@_coconut_tco  #797 (line in Coconut source)
def _foldl1E(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Sink[_Chunk, Maybe[T.Any]]:  #797 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, foldl1(func))  #798 (line in Coconut source)


#: fold :: (Monad m, Monoid a) => ConduitT a o m a
#: -- all of the inputs, combined with <>
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldl1E)  #797 (line in Coconut source)


fold: Sink[T.Any, T.Any] = sinkLazy  #803 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #803 (line in Coconut source)


#: foldE :: (Monad m, MonoFoldable mono, Monoid (Element mono)) => ConduitT mono o m (Element mono)
foldE: Sink[_Chunk, T.Any] = fuse(concat, fold)  #807 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #807 (line in Coconut source)


@_coconut_tco  #810 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[T.Any, T.Any]:  #810 (line in Coconut source)
    """
    foldMap :: (Monad m, Monoid b) => (a -> b) -> ConduitT a o m b
    """  #813 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda acc, x: (mappend)(acc, func(x)), mempty)  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #810 (line in Coconut source)


@_coconut_tco  #817 (line in Coconut source)
def foldMapE(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[_Chunk, T.Any]:  #817 (line in Coconut source)
    """
    foldMapE :: (Monad m, MonoFoldable mono, Monoid w) => (Element mono -> w) -> ConduitT mono o m w
    """  #820 (line in Coconut source)
    return _coconut_tail_call_of(foldlE)(lambda acc, x: (mappend)(acc, func(x)), mempty)  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapE)  #817 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #824 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #824 (line in Coconut source)

@_coconut_tco  #824 (line in Coconut source)
def foldWhile(func: _coconut.typing.Callable[[_coconut_typevar_A_17, _coconut_typevar_S_0], Either[T.Any, _coconut_typevar_S_0]], state: _coconut_typevar_S_0) -> Sink[_coconut_typevar_A_17, Either[T.Any, _coconut_typevar_S_0]]:  #824 (line in Coconut source)
    """
    foldWhile :: Monad m => (a -> s -> Either e s) -> s -> ConduitT a o m (Either e s)
    -- a fold that stops when func gives Left
    """  #828 (line in Coconut source)
    if TYPE_CHECKING:  #830 (line in Coconut source)
        @_coconut_tco  #830 (line in Coconut source)
        def _coconut_where_go_on_5(x: Maybe[T.Any]) -> _C:  #830 (line in Coconut source)

            _coconut_case_fields_11 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #832 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #832 (line in Coconut source)
                _coconut_case_x_6 = _coconut.fields_of(Just)(x)[0]  #832 (line in Coconut source)
                return ((lambda r: foldWhile(func, r.x) if (isinstance)(r, Right) else _Return(r)))(func(_coconut_case_x_6, state))  #832 (line in Coconut source)
            return _Return(Right(state))  #833 (line in Coconut source)


    else:  #830 (line in Coconut source)
        @_coconut_tco  #830 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #831 (line in Coconut source)
        def _coconut_where_go_on_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #830 (line in Coconut source)

            _coconut_match_check_15 = False  # type: _coconut.bool  #830 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #830 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #830 (line in Coconut source)
            if not _coconut_match_check_15:  #832 (line in Coconut source)
                if _coconut_match_args_len == 1:  #832 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #832 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Just):  #832 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Just, 'Just', 1)  # type: _coconut_matched_fields  #832 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #832 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_39[0]  #832 (line in Coconut source)
                            if not _coconut_match_kwargs:  #832 (line in Coconut source)
                                _coconut_match_check_15 = True  #832 (line in Coconut source)
                if _coconut_match_check_15:  #832 (line in Coconut source)
                    x = _coconut_match_set_name_x  #832 (line in Coconut source)

                    return _coconut_tail_call_of(((lambda r: foldWhile(func, r.x) if (isinstance)(r, Right) else _Return(r))))(func(x, state))  #832 (line in Coconut source)

            if not _coconut_match_check_15:  #833 (line in Coconut source)
                if _coconut_match_args_len == 1:  #833 (line in Coconut source)
                    if not _coconut_match_kwargs:  #833 (line in Coconut source)
                        _coconut_match_check_15 = True  #833 (line in Coconut source)
                if _coconut_match_check_15:  #833 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(Right(state))  #833 (line in Coconut source)



            if _coconut_match_check_15 is False:  #830 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on:', _coconut_match_args, _coconut_match_kwargs)  #830 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_5)  #829 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldWhile)  #824 (line in Coconut source)


@_coconut_tco  #836 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any) -> Sink[T.Any, T.Any]:  #836 (line in Coconut source)
    """
    foldM :: Monad m => (a -> b -> m a) -> a -> ConduitT b o m a
    """  #839 (line in Coconut source)
    if TYPE_CHECKING:  #841 (line in Coconut source)
        @_coconut_tco  #841 (line in Coconut source)
        def _coconut_where_go_on_6(x: Maybe[T.Any]) -> _C:  #841 (line in Coconut source)

            _coconut_case_fields_12 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #843 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #843 (line in Coconut source)
                _coconut_case_x_7 = _coconut.fields_of(Just)(x)[0]  #843 (line in Coconut source)
                return _run(func(acc, _coconut_case_x_7), _coconut_partial(foldM, func))  #843 (line in Coconut source)
            return _Return(acc)  #844 (line in Coconut source)


    else:  #841 (line in Coconut source)
        @_coconut_tco  #841 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #842 (line in Coconut source)
        def _coconut_where_go_on_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #841 (line in Coconut source)

            _coconut_match_check_16 = False  # type: _coconut.bool  #841 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #841 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #841 (line in Coconut source)
            if not _coconut_match_check_16:  #843 (line in Coconut source)
                if _coconut_match_args_len == 1:  #843 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #843 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, Just):  #843 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Just, 'Just', 1)  # type: _coconut_matched_fields  #843 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #843 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_41[0]  #843 (line in Coconut source)
                            if not _coconut_match_kwargs:  #843 (line in Coconut source)
                                _coconut_match_check_16 = True  #843 (line in Coconut source)
                if _coconut_match_check_16:  #843 (line in Coconut source)
                    x = _coconut_match_set_name_x  #843 (line in Coconut source)

                    return _coconut_tail_call_of(_run)(func(acc, x), _coconut_partial(foldM, func))  #843 (line in Coconut source)

            if not _coconut_match_check_16:  #844 (line in Coconut source)
                if _coconut_match_args_len == 1:  #844 (line in Coconut source)
                    if not _coconut_match_kwargs:  #844 (line in Coconut source)
                        _coconut_match_check_16 = True  #844 (line in Coconut source)
                if _coconut_match_check_16:  #844 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(acc)  #844 (line in Coconut source)



            if _coconut_match_check_16 is False:  #841 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on:', _coconut_match_args, _coconut_match_kwargs)  #841 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_6)  #840 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #836 (line in Coconut source)


@_coconut_tco  #847 (line in Coconut source)
def foldME(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any) -> Sink[_Chunk, T.Any]:  #847 (line in Coconut source)
    """
    foldME :: (Monad m, MonoFoldable mono) => (a -> Element mono -> m a) -> a -> ConduitT mono o m a
    """  #850 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, foldM(func, acc))  #851 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldME)  #847 (line in Coconut source)


@_coconut_tco  #854 (line in Coconut source)
def foldMapM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[T.Any, T.Any]:  #854 (line in Coconut source)
    """
    foldMapM :: (Monad m, Monoid w) => (a -> m w) -> ConduitT a o m w
    """  #857 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(mapM(func), foldMap(ident))  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapM)  #854 (line in Coconut source)


@_coconut_tco  #861 (line in Coconut source)
def foldMapME(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[_Chunk, T.Any]:  #861 (line in Coconut source)
    """
    foldMapME :: (Monad m, MonoFoldable mono, Monoid w) => (Element mono -> m w) -> ConduitT mono o m w
    """  #864 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, foldMapM(func))  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapME)  #861 (line in Coconut source)


@_coconut_tco  #868 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[T.Any, Unit]:  #868 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m ()) -> ConduitT a o m ()
    """  #871 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(_coconut_base_compose(func, (_Action, 0, False)))  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #868 (line in Coconut source)


@_coconut_tco  #875 (line in Coconut source)
def mapM_E(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sink[_Chunk, Unit]:  #875 (line in Coconut source)
    """
    mapM_E :: (Monad m, MonoFoldable mono) => (Element mono -> m ()) -> ConduitT mono o m ()
    """  #878 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, mapM_(func))  #879 (line in Coconut source)


#: length :: (Monad m, Num len) => ConduitT a o m len
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_E)  #875 (line in Coconut source)


length: Sink[T.Any, int] = foldl(lambda n, _: n + 1, 0)  #883 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #883 (line in Coconut source)


#: lengthE :: (Monad m, Num len, MonoFoldable mono) => ConduitT mono o m len
lengthE: Sink[_Chunk, int] = foldl(lambda n, x: n + len(x), 0)  #887 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #887 (line in Coconut source)


@_coconut_tco  #890 (line in Coconut source)
def lengthIf(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[T.Any, int]:  #890 (line in Coconut source)
    """
    lengthIf :: (Monad m, Num len) => (a -> Bool) -> ConduitT a o m len
    """  #893 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda n, x: n + 1 if pred(x) else n, 0)  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lengthIf)  #890 (line in Coconut source)


@_coconut_tco  #897 (line in Coconut source)
def lengthIfE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[_Chunk, int]:  #897 (line in Coconut source)
    """
    lengthIfE :: (Monad m, Num len, MonoFoldable mono) => (Element mono -> Bool) -> ConduitT mono o m len
    """  #900 (line in Coconut source)
    return _coconut_tail_call_of(foldlE)(lambda n, x: n + 1 if pred(x) else n, 0)  #901 (line in Coconut source)


#: sum :: (Monad m, Num a) => ConduitT a o m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lengthIfE)  #897 (line in Coconut source)


sum: Sink[T.Any, T.Any] = foldl((_coconut.operator.add), 0)  #905 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #905 (line in Coconut source)


#: sumE :: (Monad m, MonoFoldable mono, Num (Element mono)) => ConduitT mono o m (Element mono)
sumE: Sink[_Chunk, T.Any] = foldlE((_coconut.operator.add), 0)  #909 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #909 (line in Coconut source)


#: product :: (Monad m, Num a) => ConduitT a o m a
product: Sink[T.Any, T.Any] = foldl((_coconut.operator.mul), 1)  #913 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #913 (line in Coconut source)


#: productE :: (Monad m, MonoFoldable mono, Num (Element mono)) => ConduitT mono o m (Element mono)
productE: Sink[_Chunk, T.Any] = foldlE((_coconut.operator.mul), 1)  #917 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #917 (line in Coconut source)


# (as with Data.List's maximum, the last of equal ones is the greatest)


def _greater(x: T.Any, y: T.Any) -> T.Any:  #923 (line in Coconut source)
    return x if x > y else y  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_greater)  #923 (line in Coconut source)


def _lesser(x: T.Any, y: T.Any) -> T.Any:  #926 (line in Coconut source)
    return y if y < x else x  #926 (line in Coconut source)


#: maximum :: (Monad m, Ord a) => ConduitT a o m (Maybe a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lesser)  #926 (line in Coconut source)


maximum: Sink[T.Any, Maybe[T.Any]] = foldl1(_greater)  #930 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #930 (line in Coconut source)


#: maximumE :: (Monad m, IsSequence seq, Ord (Element seq)) => ConduitT seq o m (Maybe (Element seq))
maximumE: Sink[_Chunk, Maybe[T.Any]] = _foldl1E(_greater)  #934 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #934 (line in Coconut source)


#: minimum :: (Monad m, Ord a) => ConduitT a o m (Maybe a)
minimum: Sink[T.Any, Maybe[T.Any]] = foldl1(_lesser)  #938 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #938 (line in Coconut source)


#: minimumE :: (Monad m, IsSequence seq, Ord (Element seq)) => ConduitT seq o m (Maybe (Element seq))
minimumE: Sink[_Chunk, Maybe[T.Any]] = _foldl1E(_lesser)  #942 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #942 (line in Coconut source)


#: last :: Monad m => ConduitT a o m (Maybe a)
@_coconut_tco  #946 (line in Coconut source)
def _coconut_lambda_4(_acc: Maybe[T.Any], x):  #946 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #946 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #946 (line in Coconut source)



last: Sink[T.Any, Maybe[T.Any]] = foldl((_coconut_lambda_4), _none)  #947 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #946 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #949 (line in Coconut source)

@_coconut_tco  #949 (line in Coconut source)
def lastDef(default: _coconut_typevar_A_18) -> Sink[_coconut_typevar_A_18, _coconut_typevar_A_18]:  #949 (line in Coconut source)
    """
    lastDef :: Monad m => a -> ConduitT a o m a
    """  #952 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda _, x: x, default)  #953 (line in Coconut source)


#: lastE :: (Monad m, IsSequence seq) => ConduitT seq o m (Maybe (Element seq))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastDef)  #949 (line in Coconut source)


@_coconut_tco  #957 (line in Coconut source)
def _coconut_lambda_5(acc: Maybe[T.Any], x):  #957 (line in Coconut source)
    if x:  #957 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x[-1])  #957 (line in Coconut source)
    return acc  #957 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5)  #957 (line in Coconut source)



lastE: Sink[_Chunk, Maybe[T.Any]] = foldl((_coconut_lambda_5), _none)  #958 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #957 (line in Coconut source)


#: asum :: (Monad m, Alternative f) => ConduitT (f a) o m (f a)
asum: Sink[T.Any, T.Any] = foldl(alt, empty)  #961 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #961 (line in Coconut source)


# Sinks that stop when they've found what they want:


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #967 (line in Coconut source)

@_coconut_tco  #967 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_19], bool]) -> Sink[_coconut_typevar_A_19, Maybe[_coconut_typevar_A_19]]:  #967 (line in Coconut source)
    """
    find :: Monad m => (a -> Bool) -> ConduitT a o m (Maybe a)
    """  #970 (line in Coconut source)
    if TYPE_CHECKING:  #972 (line in Coconut source)
        @_coconut_tco  #972 (line in Coconut source)
        def _coconut_where_go_on_7(x: Maybe[T.Any]) -> _C:  #972 (line in Coconut source)

            _coconut_case_instance_0 = _coconut.instance_of(Just, _coconut.typing.cast(Just, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #974 (line in Coconut source)
            if _coconut.is_instance(x, _coconut_case_instance_0):  #974 (line in Coconut source)
                found = x  #974 (line in Coconut source)
                return _Return(found) if pred(found.x) else find(pred)  #974 (line in Coconut source)
            return _Return(nothing)  #975 (line in Coconut source)


    else:  #972 (line in Coconut source)
        @_coconut_tco  #972 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #973 (line in Coconut source)
        def _coconut_where_go_on_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #972 (line in Coconut source)

            _coconut_match_check_17 = False  # type: _coconut.bool  #972 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #972 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #972 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #972 (line in Coconut source)
            if not _coconut_match_check_17:  #974 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #974 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #974 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #974 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_42, Just):  #974 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_42  #974 (line in Coconut source)
                        if not _coconut_match_kwargs:  #974 (line in Coconut source)
                            _coconut_match_check_17 = True  #974 (line in Coconut source)
                if _coconut_match_check_17:  #974 (line in Coconut source)
                    found = _coconut_match_set_name_found  #974 (line in Coconut source)

                    if pred(found.x):  #974 (line in Coconut source)
                        return _coconut_tail_call_of(_Return)(found)  #974 (line in Coconut source)
                    return _coconut_tail_call_of(find)(pred)  #974 (line in Coconut source)

            if not _coconut_match_check_17:  #975 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #975 (line in Coconut source)
                if _coconut_match_args_len == 1:  #975 (line in Coconut source)
                    if not _coconut_match_kwargs:  #975 (line in Coconut source)
                        _coconut_match_check_17 = True  #975 (line in Coconut source)
                if _coconut_match_check_17:  #975 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(nothing)  #975 (line in Coconut source)



            if _coconut_match_check_17 is False:  #972 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on:', _coconut_match_args, _coconut_match_kwargs)  #972 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_7)  #971 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #967 (line in Coconut source)


@_coconut_tco  #978 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[T.Any, bool]:  #978 (line in Coconut source)
    """
    any :: Monad m => (a -> Bool) -> ConduitT a o m Bool
    """  #981 (line in Coconut source)
    return _coconut_tail_call_of(find(pred).__fmap__)(_coconut_complex_partial(isinstance, {1: Just}, 2, ()))  #982 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #978 (line in Coconut source)


@_coconut_tco  #985 (line in Coconut source)
def anyE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[_Chunk, bool]:  #985 (line in Coconut source)
    """
    anyE :: (Monad m, MonoFoldable mono) => (Element mono -> Bool) -> ConduitT mono o m Bool
    """  #988 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, any(pred))  #989 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyE)  #985 (line in Coconut source)


@_coconut_tco  #992 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[T.Any, bool]:  #992 (line in Coconut source)
    """
    all :: Monad m => (a -> Bool) -> ConduitT a o m Bool
    """  #995 (line in Coconut source)
    return _coconut_tail_call_of(any(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False))).__fmap__)((_coconut.operator.not_))  #996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #992 (line in Coconut source)


@_coconut_tco  #999 (line in Coconut source)
def allE(pred: _coconut.typing.Callable[[T.Any], bool]) -> Sink[_Chunk, bool]:  #999 (line in Coconut source)
    """
    allE :: (Monad m, MonoFoldable mono) => (Element mono -> Bool) -> ConduitT mono o m Bool
    """  #1002 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(concat, all(pred))  #1003 (line in Coconut source)


#: and :: Monad m => ConduitT Bool o m Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(allE)  #999 (line in Coconut source)


and_: Sink[bool, bool] = all(ident)  #1007 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1007 (line in Coconut source)


#: andE :: (Monad m, MonoFoldable mono, Element mono ~ Bool) => ConduitT mono o m Bool
andE: Sink[_Chunk, bool] = allE(ident)  #1011 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1011 (line in Coconut source)


#: or :: Monad m => ConduitT Bool o m Bool
or_: Sink[bool, bool] = any(ident)  #1015 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1015 (line in Coconut source)


#: orE :: (Monad m, MonoFoldable mono, Element mono ~ Bool) => ConduitT mono o m Bool
orE: Sink[_Chunk, bool] = anyE(ident)  #1019 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1019 (line in Coconut source)


@_coconut_tco  #1022 (line in Coconut source)
def elem(x: T.Any) -> Sink[T.Any, bool]:  #1022 (line in Coconut source)
    """
    elem :: (Monad m, Eq a) => a -> ConduitT a o m Bool
    """  #1025 (line in Coconut source)
    return _coconut_tail_call_of(any)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #1026 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #1022 (line in Coconut source)


@_coconut_tco  #1029 (line in Coconut source)
def elemE(x: T.Any) -> Sink[_Chunk, bool]:  #1029 (line in Coconut source)
    """
    elemE :: (Monad m, IsSequence seq, Eq (Element seq)) => Element seq -> ConduitT seq o m Bool
    """  #1032 (line in Coconut source)
    return _coconut_tail_call_of(any)(lambda chunk: x in chunk)  #1033 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemE)  #1029 (line in Coconut source)


@_coconut_tco  #1036 (line in Coconut source)
def notElem(x: T.Any) -> Sink[T.Any, bool]:  #1036 (line in Coconut source)
    """
    notElem :: (Monad m, Eq a) => a -> ConduitT a o m Bool
    """  #1039 (line in Coconut source)
    return _coconut_tail_call_of(elem(x).__fmap__)((_coconut.operator.not_))  #1040 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #1036 (line in Coconut source)


@_coconut_tco  #1043 (line in Coconut source)
def notElemE(x: T.Any) -> Sink[_Chunk, bool]:  #1043 (line in Coconut source)
    """
    notElemE :: (Monad m, IsSequence seq, Eq (Element seq)) => Element seq -> ConduitT seq o m Bool
    """  #1046 (line in Coconut source)
    return _coconut_tail_call_of(elemE(x).__fmap__)((_coconut.operator.not_))  #1047 (line in Coconut source)


# The next inputs:

#: awaitNonNull :: (Monad m, MonoFoldable a) => ConduitT a o m (Maybe (NonNull a))
#: -- the next chunk that isn't empty
if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElemE)  #1043 (line in Coconut source)


awaitNonNull: Sink[_Chunk, Maybe[_Chunk]] = find(bool)  #1054 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1054 (line in Coconut source)

#: head :: Monad m => ConduitT a o m (Maybe a)
#: head = await
head: Sink[T.Any, Maybe[T.Any]] = await_  #1058 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1058 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1061 (line in Coconut source)

@_coconut_tco  #1061 (line in Coconut source)
def headDef(default: _coconut_typevar_A_20) -> Sink[_coconut_typevar_A_20, _coconut_typevar_A_20]:  #1061 (line in Coconut source)
    """
    headDef :: Monad m => a -> ConduitT a o m a
    """  #1064 (line in Coconut source)
    return _coconut_tail_call_of(head.__fmap__)(_coconut_partial(maybe, default, ident))  #1065 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headDef)  #1061 (line in Coconut source)


@_coconut_tco  #1068 (line in Coconut source)
def _first(chunk: Maybe[_Chunk]) -> _C:  #1068 (line in Coconut source)
    _coconut_match_to_1 = chunk  #1069 (line in Coconut source)
    _coconut_match_check_18 = False  #1069 (line in Coconut source)
    if TYPE_CHECKING:  #1069 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1069 (line in Coconut source)
        x = _coconut_sentinel  #1069 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Just):  #1069 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #1069 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #1069 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_43[0]  #1069 (line in Coconut source)
            _coconut_match_check_18 = True  #1069 (line in Coconut source)
    if _coconut_match_check_18:  #1069 (line in Coconut source)
        x = _coconut_match_set_name_x  #1069 (line in Coconut source)
    if _coconut_match_check_18:  #1069 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_leave(x[1:]), lambda: _Return(Just(x[0])))  #1070 (line in Coconut source)
    elif TYPE_CHECKING:  #1070 (line in Coconut source)
        try: assert not _coconut.isinstance(chunk, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #1070 (line in Coconut source)
        finally: pass  #1070 (line in Coconut source)
    return _coconut_tail_call_of(_Return)(nothing)  #1071 (line in Coconut source)


#: headE :: (Monad m, IsSequence seq) => ConduitT seq o m (Maybe (Element seq))
#: -- the next element
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #1068 (line in Coconut source)


headE: Sink[_Chunk, Maybe[T.Any]] = _Under(awaitNonNull, _Then(_first))  #1076 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1076 (line in Coconut source)


@_coconut_tco  #1079 (line in Coconut source)
def _back(func: _coconut.typing.Callable[[T.Any], T.Any], x: Maybe[T.Any]) -> _C:  #1079 (line in Coconut source)
    """Puts x back, if there is one, and gives func on it."""  #1080 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_maybe_do(leftover, x), lambda: _Return(func(x)))  #1081 (line in Coconut source)


#: peek :: Monad m => ConduitT a o m (Maybe a)
#: -- the next input, which stays there
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_back)  #1079 (line in Coconut source)


peek: Sink[T.Any, Maybe[T.Any]] = _Under(await_, _Then(_coconut_partial(_back, ident)))  #1086 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1086 (line in Coconut source)

#: peekE :: (Monad m, MonoFoldable mono) => ConduitT mono o m (Maybe (Element mono))
peekE: Sink[_Chunk, Maybe[T.Any]] = _Under(awaitNonNull, _Then(_coconut_partial(_back, _coconut_partial(fmap, _coconut.operator.itemgetter((0))))))  #1089 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1089 (line in Coconut source)

#: null :: Monad m => ConduitT a o m Bool
#: -- whether there isn't any more input
null: Sink[T.Any, bool] = _Under(await_, _Then(_coconut_lambda_partial(_back, lambda x: not (isinstance)(x, Just))))  #1093 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1093 (line in Coconut source)

#: nullE :: (Monad m, MonoFoldable mono) => ConduitT mono o m Bool
nullE: Sink[_Chunk, bool] = _Under(awaitNonNull, _Then(_coconut_lambda_partial(_back, lambda x: not (isinstance)(x, Just))))  #1096 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1096 (line in Coconut source)


# Sinks that write:


@_coconut_tco  #1102 (line in Coconut source)
def sinkHandle(handle: T.Any) -> Sink[bytes, Unit]:  #1102 (line in Coconut source)
    """
    sinkHandle :: MonadIO m => Handle -> ConduitT ByteString o m ()
    -- (doesn't flush or close the handle)
    """  #1106 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda bs: liftIO(_B.hPut(handle, bs)))  #1107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkHandle)  #1102 (line in Coconut source)


@_coconut_tco  #1110 (line in Coconut source)
def sinkIOHandle(open: IO[T.Any]) -> Sink[bytes, Unit]:  #1110 (line in Coconut source)
    """
    sinkIOHandle :: MonadResource m => IO Handle -> ConduitT ByteString o m ()
    """  #1113 (line in Coconut source)
    return _coconut_tail_call_of(bracketP)(open, _IO.hClose, sinkHandle)  #1114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkIOHandle)  #1110 (line in Coconut source)


@_coconut_tco  #1117 (line in Coconut source)
def sinkFile(path: str) -> Sink[bytes, Unit]:  #1117 (line in Coconut source)
    """
    sinkFile :: MonadResource m => FilePath -> ConduitT ByteString o m ()
    """  #1120 (line in Coconut source)
    return _coconut_tail_call_of(sinkIOHandle)(_IO.openBinaryFile(path, _IO.WriteMode()))  #1121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkFile)  #1117 (line in Coconut source)


sinkFileBS = sinkFile  #1124 (line in Coconut source)


@_coconut_tco  #1127 (line in Coconut source)
def _beside(path: str) -> IO[(_coconut.typing.Tuple[str, T.Any])]:  #1127 (line in Coconut source)
    """A temporary file that can be moved to path."""  #1128 (line in Coconut source)
    return _coconut_tail_call_of(_IO.openBinaryTempFile)(takeDirectory(path), takeFileName(path) + ".tmp")  #1129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beside)  #1127 (line in Coconut source)


@_coconut_tco  #1132 (line in Coconut source)
def _discard(file: (_coconut.typing.Tuple[str, T.Any])) -> IO[Unit]:  #1132 (line in Coconut source)
    """Closes and removes a temporary file, if it's still there."""  #1133 (line in Coconut source)
    @_coconut_tco  #1134 (line in Coconut source)
    def _coconut_lambda_6(e: FileNotFoundError):  #1134 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #1134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"FileNotFoundError": lambda: FileNotFoundError})  #1134 (line in Coconut source)



    return _coconut_tail_call_of(finally_)(_IO.hClose(file[1]), catch(removeFile(file[0]), _coconut_lambda_6))  #1134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discard)  #1132 (line in Coconut source)


@_coconut_tco  #1137 (line in Coconut source)
def _keep(path: str, file: (_coconut.typing.Tuple[str, T.Any])) -> IO[Unit]:  #1137 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_IO.hClose(file[1]), renameFile(file[0], path))  #1137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #1137 (line in Coconut source)


@_coconut_tco  #1140 (line in Coconut source)
def sinkFileCautious(path: str) -> Sink[bytes, Unit]:  #1140 (line in Coconut source)
    """
    sinkFileCautious :: MonadResource m => FilePath -> ConduitM ByteString o m ()
    -- writes to a temporary file, which replaces the one at path at the end;
    --  if something fails before that, the one at path stays as it was
    """  #1145 (line in Coconut source)
    return _coconut_tail_call_of(bracketP)(_beside(path), _discard, lambda file: _then(sinkHandle(file[1]), lambda: _Action(liftIO(_keep(path, file)))))  #1146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkFileCautious)  #1140 (line in Coconut source)


@_coconut_tco  #1149 (line in Coconut source)
def sinkTempFile(directory: str, template: str) -> Sink[bytes, str]:  #1149 (line in Coconut source)
    """
    sinkTempFile :: MonadResource m => FilePath -> String -> ConduitM ByteString o m FilePath
    -- writes to a new file, which is removed at the end of the ResourceT, and
    --  gives its path
    """  #1154 (line in Coconut source)
    if TYPE_CHECKING:  #1155 (line in Coconut source)
        _coconut_lambda_7 = (  #1156 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #1155 (line in Coconut source)
            _then(sinkHandle(handle), lambda: _run(liftIO(_IO.hClose(handle)), lambda _: _Return(path))))) for [_coconut_wildcard, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #1156 (line in Coconut source)
            [path, handle] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #1155 (line in Coconut source)
    else:  #1155 (line in Coconut source)
        @_coconut_tco  #1155 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1155 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1155 (line in Coconut source)
            _coconut_match_check_19 = False  #1155 (line in Coconut source)
            if TYPE_CHECKING:  #1155 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #1155 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #1155 (line in Coconut source)
                path = _coconut_sentinel  #1155 (line in Coconut source)
                handle = _coconut_sentinel  #1155 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1155 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1155 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #1155 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 2):  #1155 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44[1]  #1155 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_45) == 2):  #1155 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_45[0]  #1155 (line in Coconut source)
                        _coconut_match_set_name_handle = _coconut_match_temp_45[1]  #1155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1155 (line in Coconut source)
                            _coconut_match_check_19 = True  #1155 (line in Coconut source)
            if _coconut_match_check_19:  #1155 (line in Coconut source)
                path = _coconut_match_set_name_path  #1155 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #1155 (line in Coconut source)
            if _coconut_match_check_19 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #1155 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_run(allocate(_IO.openBinaryTempFile(directory, template), _discard), def ((_, (path, handle))) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1155 (line in Coconut source)
            if _coconut_match_check_19 is False:  #1155 (line in Coconut source)
                raise _coconut_FunctionMatchError('_run(allocate(_IO.openBinaryTempFile(directory, template), _discard), def ((_, (path, handle))) => (', _coconut_match_args, _coconut_match_kwargs)  #1155 (line in Coconut source)
            return _coconut_tail_call_of(_then)(sinkHandle(handle), lambda: _run(liftIO(_IO.hClose(handle)), lambda _: _Return(path)))  #1156 (line in Coconut source)

    return _coconut_tail_call_of(_run)(allocate(_IO.openBinaryTempFile(directory, template), _discard), ((lambda _coconut_lambda_arg_0: ([((  #1155 (line in Coconut source)
        _then(sinkHandle(handle), lambda: _run(liftIO(_IO.hClose(handle)), lambda _: _Return(path))))) for [_coconut_wildcard, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #1156 (line in Coconut source)
        [path, handle] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7))  #1155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkTempFile)  #1149 (line in Coconut source)


@_coconut_tco  #1160 (line in Coconut source)
def sinkSystemTempFile(template: str) -> Sink[bytes, str]:  #1160 (line in Coconut source)
    """
    sinkSystemTempFile :: MonadResource m => String -> ConduitM ByteString o m FilePath
    """  #1163 (line in Coconut source)
    return _coconut_tail_call_of(_run)(liftIO(getTemporaryDirectory), _coconut_complex_partial(sinkTempFile, {1: template}, 2, ()))  #1164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkSystemTempFile)  #1160 (line in Coconut source)


@_coconut_tco  #1167 (line in Coconut source)
def withSinkFile(path: str, use: _coconut.typing.Callable[[Sink[bytes, Unit]], T.Any]) -> T.Any:  #1167 (line in Coconut source)
    """
    withSinkFile :: (MonadUnliftIO m, MonadIO n) => FilePath -> (ConduitM ByteString o n () -> m a) -> m a
    -- sinkFile, without a ResourceT
    """  #1171 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: _IO.withBinaryFile(path, _IO.WriteMode(), _coconut_base_compose(sinkHandle, (use, 0, False), (run, 0, False))))  #1172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSinkFile)  #1167 (line in Coconut source)


@_coconut_tco  #1175 (line in Coconut source)
def withSinkFileBuilder(path: str, use: _coconut.typing.Callable[[Sink[Builder, Unit]], T.Any]) -> T.Any:  #1175 (line in Coconut source)
    """
    withSinkFileBuilder :: (MonadUnliftIO m, MonadIO n) => FilePath -> (ConduitM Builder o n () -> m a) -> m a
    """  #1178 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: _IO.withBinaryFile(path, _IO.WriteMode(), _coconut_base_compose(sinkHandleBuilder, (use, 0, False), (run, 0, False))))  #1179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSinkFileBuilder)  #1175 (line in Coconut source)


@_coconut_tco  #1182 (line in Coconut source)
def withSinkFileCautious(path: str, use: _coconut.typing.Callable[[Sink[bytes, Unit]], T.Any]) -> T.Any:  #1182 (line in Coconut source)
    """
    withSinkFileCautious :: (MonadUnliftIO m, MonadIO n) => FilePath -> (ConduitM ByteString o n () -> m a) -> m a
    -- sinkFileCautious, without a ResourceT
    """  #1186 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: bracket(_beside(path), _discard, lambda file:  #1187 (line in Coconut source)
        ((bind)(run(use(sinkHandle(file[1]))), (lambda result: (seqM)(_keep(path, file), pure(result)))))))  #1188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSinkFileCautious)  #1182 (line in Coconut source)


@_coconut_tco  #1192 (line in Coconut source)
def sinkHandleBuilder(handle: T.Any) -> Sink[Builder, Unit]:  #1192 (line in Coconut source)
    """
    sinkHandleBuilder :: MonadIO m => Handle -> ConduitM Builder o m ()
    """  #1195 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda builder: liftIO(hPutBuilder(handle, builder)))  #1196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkHandleBuilder)  #1192 (line in Coconut source)


@_coconut_tco  #1199 (line in Coconut source)
def sinkHandleFlush(handle: T.Any) -> Sink[Flush[bytes], Unit]:  #1199 (line in Coconut source)
    """
    sinkHandleFlush :: MonadIO m => Handle -> ConduitM (Flush ByteString) o m ()
    """  #1202 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda x: liftIO(_B.hPut(handle, x.x) if (isinstance)(x, Chunk) else _IO.hFlush(handle)))  #1203 (line in Coconut source)


#: print :: (Show a, MonadIO m) => ConduitT a o m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkHandleFlush)  #1199 (line in Coconut source)


print: Sink[T.Any, Unit] = mapM_(_coconut_base_compose(_print, (liftIO, 0, False)))  #1207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1207 (line in Coconut source)

#: stdout :: MonadIO m => ConduitT ByteString o m ()
stdout: Sink[bytes, Unit] = sinkHandle(_IO.stdout)  #1210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1210 (line in Coconut source)

#: stderr :: MonadIO m => ConduitT ByteString o m ()
stderr: Sink[bytes, Unit] = sinkHandle(_IO.stderr)  #1213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1213 (line in Coconut source)


# Using one stream to divide up another:


@_coconut_tco  #1219 (line in Coconut source)
def mapAccumS(  #1219 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], Sink[T.Any, T.Any]], state: T.Any, source: Source[T.Any]  #1220 (line in Coconut source)
    ) -> Sink[T.Any, T.Any]:  #1221 (line in Coconut source)
    """
    mapAccumS :: Monad m => (a -> s -> ConduitT b Void m s) -> s -> ConduitT () b m () -> ConduitT a Void m s
    -- for each input, runs the sink func(input, state) on some more of source,
    --  which gives the next state
    """  #1226 (line in Coconut source)
    @_coconut_tco  #1227 (line in Coconut source)
    def _coconut_where_go_0(rest: SealedConduitT[T.Any, T.Any, T.Any], s: T.Any) -> _C:  #1228 (line in Coconut source)
        if TYPE_CHECKING:  #1230 (line in Coconut source)
            @_coconut_tco  #1230 (line in Coconut source)
            def _coconut_where_on_input_6(x: Maybe[T.Any]) -> _C:  #1230 (line in Coconut source)

                _coconut_case_fields_13 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1232 (line in Coconut source)
                if _coconut.isinstance(x, Just):  #1232 (line in Coconut source)
                    _coconut_case_x_8 = _coconut.fields_of(Just)(x)[0]  #1232 (line in Coconut source)
                    if TYPE_CHECKING:  #1233 (line in Coconut source)
                        _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(_coconut_where_go_0(rest2, s2)) for [rest2, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1233 (line in Coconut source)
                    else:  #1233 (line in Coconut source)
                        @_coconut_tco  #1233 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #1233 (line in Coconut source)
                        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1233 (line in Coconut source)
                            _coconut_match_check_20 = False  #1233 (line in Coconut source)
                            if TYPE_CHECKING:  #1233 (line in Coconut source)
                                _coconut_match_set_name_rest2 = _coconut_sentinel  #1233 (line in Coconut source)
                                _coconut_match_set_name_s2 = _coconut_sentinel  #1233 (line in Coconut source)
                                rest2 = _coconut_sentinel  #1233 (line in Coconut source)
                                s2 = _coconut_sentinel  #1233 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1233 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1233 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #1233 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut_match_args[0]  #1233 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2):  #1233 (line in Coconut source)
                                    _coconut_match_set_name_rest2 = _coconut_match_temp_46[0]  #1233 (line in Coconut source)
                                    _coconut_match_set_name_s2 = _coconut_match_temp_46[1]  #1233 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1233 (line in Coconut source)
                                        _coconut_match_check_20 = True  #1233 (line in Coconut source)
                            if _coconut_match_check_20:  #1233 (line in Coconut source)
                                rest2 = _coconut_match_set_name_rest2  #1233 (line in Coconut source)
                                s2 = _coconut_match_set_name_s2  #1233 (line in Coconut source)
                            if _coconut_match_check_20 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #1233 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just(x)) = _run(connectResume(rest, func(x, s)), def ((rest2, s2)) => go(rest2, s2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1233 (line in Coconut source)
                            if _coconut_match_check_20 is False:  #1233 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(Just(x)) = _run(connectResume(rest, func(x, s)), def ((rest2, s2)) => go(rest2, s2))', _coconut_match_args, _coconut_match_kwargs)  #1233 (line in Coconut source)
                            return _coconut_tail_call_of(_coconut_where_go_0)(rest2, s2)  #1233 (line in Coconut source)

                    return _run(connectResume(rest, func(_coconut_case_x_8, s)), ((lambda _coconut_lambda_arg_0: ([(_coconut_where_go_0(rest2, s2)) for [rest2, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8))  #1232 (line in Coconut source)
                return _Return(s)  #1233 (line in Coconut source)


        else:  #1230 (line in Coconut source)
            @_coconut_tco  #1230 (line in Coconut source)
            @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #1231 (line in Coconut source)
            def _coconut_where_on_input_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1230 (line in Coconut source)

                _coconut_match_check_21 = False  # type: _coconut.bool  #1230 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1230 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1230 (line in Coconut source)
                if not _coconut_match_check_21:  #1232 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1232 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[0]  #1232 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_47, Just):  #1232 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Just, 'Just', 1)  # type: _coconut_matched_fields  #1232 (line in Coconut source)
                            if _coconut_match_temp_48 is not None:  #1232 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_48[0]  #1232 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1232 (line in Coconut source)
                                    _coconut_match_check_21 = True  #1232 (line in Coconut source)
                    if _coconut_match_check_21:  #1232 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1232 (line in Coconut source)

                        if TYPE_CHECKING:  #1233 (line in Coconut source)
                            _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(_coconut_where_go_0(rest2, s2)) for [rest2, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1233 (line in Coconut source)
                        else:  #1233 (line in Coconut source)
                            @_coconut_tco  #1233 (line in Coconut source)
                            @_coconut_match_params('1 _coconut_match_arg_0')  #1233 (line in Coconut source)
                            def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1233 (line in Coconut source)
                                _coconut_match_check_20 = False  #1233 (line in Coconut source)
                                if TYPE_CHECKING:  #1233 (line in Coconut source)
                                    _coconut_match_set_name_rest2 = _coconut_sentinel  #1233 (line in Coconut source)
                                    _coconut_match_set_name_s2 = _coconut_sentinel  #1233 (line in Coconut source)
                                    rest2 = _coconut_sentinel  #1233 (line in Coconut source)
                                    s2 = _coconut_sentinel  #1233 (line in Coconut source)
                                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1233 (line in Coconut source)

                                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1233 (line in Coconut source)
                                if _coconut_match_args_len == 1:  #1233 (line in Coconut source)
                                    _coconut_match_temp_46 = _coconut_match_args[0]  #1233 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2):  #1233 (line in Coconut source)
                                        _coconut_match_set_name_rest2 = _coconut_match_temp_46[0]  #1233 (line in Coconut source)
                                        _coconut_match_set_name_s2 = _coconut_match_temp_46[1]  #1233 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #1233 (line in Coconut source)
                                            _coconut_match_check_20 = True  #1233 (line in Coconut source)
                                if _coconut_match_check_20:  #1233 (line in Coconut source)
                                    rest2 = _coconut_match_set_name_rest2  #1233 (line in Coconut source)
                                    s2 = _coconut_match_set_name_s2  #1233 (line in Coconut source)
                                if _coconut_match_check_20 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #1233 (line in Coconut source)
                                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just(x)) = _run(connectResume(rest, func(x, s)), def ((rest2, s2)) => go(rest2, s2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1233 (line in Coconut source)
                                if _coconut_match_check_20 is False:  #1233 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('case(Just(x)) = _run(connectResume(rest, func(x, s)), def ((rest2, s2)) => go(rest2, s2))', _coconut_match_args, _coconut_match_kwargs)  #1233 (line in Coconut source)
                                return _coconut_tail_call_of(_coconut_where_go_0)(rest2, s2)  #1233 (line in Coconut source)

                        return _coconut_tail_call_of(_run)(connectResume(rest, func(x, s)), ((lambda _coconut_lambda_arg_0: ([(_coconut_where_go_0(rest2, s2)) for [rest2, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8))  #1232 (line in Coconut source)

                if not _coconut_match_check_21:  #1233 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1233 (line in Coconut source)
                            _coconut_match_check_21 = True  #1233 (line in Coconut source)
                    if _coconut_match_check_21:  #1233 (line in Coconut source)

                        return _coconut_tail_call_of(_Return)(s)  #1233 (line in Coconut source)



                if _coconut_match_check_21 is False:  #1230 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case def on_input:', _coconut_match_args, _coconut_match_kwargs)  #1230 (line in Coconut source)




        return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_6)  #1229 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"SealedConduitT": lambda: SealedConduitT, "T": lambda: T, "_C": lambda: _C})  #1228 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(sealConduitT(source), state)  #1227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumS)  #1219 (line in Coconut source)


__all__ = [  #1236 (line in Coconut source)
    "yieldMany",  #1237 (line in Coconut source)
    "unfold",  #1238 (line in Coconut source)
    "enumFromTo",  #1239 (line in Coconut source)
    "iterate",  #1240 (line in Coconut source)
    "repeat",  #1241 (line in Coconut source)
    "replicate",  #1242 (line in Coconut source)
    "sourceLazy",  #1243 (line in Coconut source)
    "repeatM",  #1244 (line in Coconut source)
    "repeatWhileM",  #1245 (line in Coconut source)
    "replicateM",  #1246 (line in Coconut source)
    "sourceFile",  #1247 (line in Coconut source)
    "sourceFileBS",  #1248 (line in Coconut source)
    "sourceHandle",  #1249 (line in Coconut source)
    "sourceHandleUnsafe",  #1250 (line in Coconut source)
    "sourceIOHandle",  #1251 (line in Coconut source)
    "stdin",  #1252 (line in Coconut source)
    "withSourceFile",  #1253 (line in Coconut source)
    "sourceDirectory",  #1254 (line in Coconut source)
    "sourceDirectoryDeep",  #1255 (line in Coconut source)
    "sinkNull",  #1256 (line in Coconut source)
    "sinkList",  #1257 (line in Coconut source)
    "sinkVector",  #1258 (line in Coconut source)
    "sinkVectorN",  #1259 (line in Coconut source)
    "sinkLazy",  #1260 (line in Coconut source)
    "sinkLazyBuilder",  #1261 (line in Coconut source)
    "map",  #1262 (line in Coconut source)
    "mapE",  #1263 (line in Coconut source)
    "omapE",  #1264 (line in Coconut source)
    "concat",  #1265 (line in Coconut source)
    "concatMap",  #1266 (line in Coconut source)
    "concatMapE",  #1267 (line in Coconut source)
    "filter",  #1268 (line in Coconut source)
    "filterE",  #1269 (line in Coconut source)
    "mapM",  #1270 (line in Coconut source)
    "mapME",  #1271 (line in Coconut source)
    "omapME",  #1272 (line in Coconut source)
    "iterM",  #1273 (line in Coconut source)
    "concatMapM",  #1274 (line in Coconut source)
    "filterM",  #1275 (line in Coconut source)
    "filterME",  #1276 (line in Coconut source)
    "take",  #1277 (line in Coconut source)
    "takeE",  #1278 (line in Coconut source)
    "takeWhile",  #1279 (line in Coconut source)
    "takeWhileE",  #1280 (line in Coconut source)
    "takeExactly",  #1281 (line in Coconut source)
    "takeExactlyE",  #1282 (line in Coconut source)
    "takeExactlyUntilE",  #1283 (line in Coconut source)
    "line",  #1284 (line in Coconut source)
    "lineAscii",  #1285 (line in Coconut source)
    "mapWhile",  #1286 (line in Coconut source)
    "peekForever",  #1287 (line in Coconut source)
    "peekForeverE",  #1288 (line in Coconut source)
    "scanl",  #1289 (line in Coconut source)
    "scanlM",  #1290 (line in Coconut source)
    "mapAccumWhile",  #1291 (line in Coconut source)
    "mapAccumWhileM",  #1292 (line in Coconut source)
    "concatMapAccum",  #1293 (line in Coconut source)
    "concatMapAccumM",  #1294 (line in Coconut source)
    "intersperse",  #1295 (line in Coconut source)
    "slidingWindow",  #1296 (line in Coconut source)
    "conduitVector",  #1297 (line in Coconut source)
    "chunksOfE",  #1298 (line in Coconut source)
    "chunksOfExactlyE",  #1299 (line in Coconut source)
    "splitOnUnboundedE",  #1300 (line in Coconut source)
    "linesUnbounded",  #1301 (line in Coconut source)
    "linesUnboundedAscii",  #1302 (line in Coconut source)
    "unlines",  #1303 (line in Coconut source)
    "unlinesAscii",  #1304 (line in Coconut source)
    "encodeUtf8",  #1305 (line in Coconut source)
    "decodeUtf8",  #1306 (line in Coconut source)
    "decodeUtf8Lenient",  #1307 (line in Coconut source)
    "builderToByteString",  #1308 (line in Coconut source)
    "unsafeBuilderToByteString",  #1309 (line in Coconut source)
    "builderToByteStringFlush",  #1310 (line in Coconut source)
    "drop",  #1311 (line in Coconut source)
    "dropE",  #1312 (line in Coconut source)
    "dropWhile",  #1313 (line in Coconut source)
    "dropWhileE",  #1314 (line in Coconut source)
    "foldl",  #1315 (line in Coconut source)
    "foldlE",  #1316 (line in Coconut source)
    "foldl1",  #1317 (line in Coconut source)
    "fold",  #1318 (line in Coconut source)
    "foldE",  #1319 (line in Coconut source)
    "foldMap",  #1320 (line in Coconut source)
    "foldMapE",  #1321 (line in Coconut source)
    "foldWhile",  #1322 (line in Coconut source)
    "foldM",  #1323 (line in Coconut source)
    "foldME",  #1324 (line in Coconut source)
    "foldMapM",  #1325 (line in Coconut source)
    "foldMapME",  #1326 (line in Coconut source)
    "mapM_",  #1327 (line in Coconut source)
    "mapM_E",  #1328 (line in Coconut source)
    "length",  #1329 (line in Coconut source)
    "lengthE",  #1330 (line in Coconut source)
    "lengthIf",  #1331 (line in Coconut source)
    "lengthIfE",  #1332 (line in Coconut source)
    "sum",  #1333 (line in Coconut source)
    "sumE",  #1334 (line in Coconut source)
    "product",  #1335 (line in Coconut source)
    "productE",  #1336 (line in Coconut source)
    "maximum",  #1337 (line in Coconut source)
    "maximumE",  #1338 (line in Coconut source)
    "minimum",  #1339 (line in Coconut source)
    "minimumE",  #1340 (line in Coconut source)
    "last",  #1341 (line in Coconut source)
    "lastDef",  #1342 (line in Coconut source)
    "lastE",  #1343 (line in Coconut source)
    "asum",  #1344 (line in Coconut source)
    "find",  #1345 (line in Coconut source)
    "any",  #1346 (line in Coconut source)
    "anyE",  #1347 (line in Coconut source)
    "all",  #1348 (line in Coconut source)
    "allE",  #1349 (line in Coconut source)
    "and_",  #1350 (line in Coconut source)
    "andE",  #1351 (line in Coconut source)
    "or_",  #1352 (line in Coconut source)
    "orE",  #1353 (line in Coconut source)
    "elem",  #1354 (line in Coconut source)
    "elemE",  #1355 (line in Coconut source)
    "notElem",  #1356 (line in Coconut source)
    "notElemE",  #1357 (line in Coconut source)
    "awaitNonNull",  #1358 (line in Coconut source)
    "head",  #1359 (line in Coconut source)
    "headDef",  #1360 (line in Coconut source)
    "headE",  #1361 (line in Coconut source)
    "peek",  #1362 (line in Coconut source)
    "peekE",  #1363 (line in Coconut source)
    "null",  #1364 (line in Coconut source)
    "nullE",  #1365 (line in Coconut source)
    "sinkHandle",  #1366 (line in Coconut source)
    "sinkIOHandle",  #1367 (line in Coconut source)
    "sinkFile",  #1368 (line in Coconut source)
    "sinkFileBS",  #1369 (line in Coconut source)
    "sinkFileCautious",  #1370 (line in Coconut source)
    "sinkTempFile",  #1371 (line in Coconut source)
    "sinkSystemTempFile",  #1372 (line in Coconut source)
    "withSinkFile",  #1373 (line in Coconut source)
    "withSinkFileBuilder",  #1374 (line in Coconut source)
    "withSinkFileCautious",  #1375 (line in Coconut source)
    "sinkHandleBuilder",  #1376 (line in Coconut source)
    "sinkHandleFlush",  #1377 (line in Coconut source)
    "print",  #1378 (line in Coconut source)
    "stdout",  #1379 (line in Coconut source)
    "stderr",  #1380 (line in Coconut source)
    "mapAccumS"]  #1381 (line in Coconut source)
