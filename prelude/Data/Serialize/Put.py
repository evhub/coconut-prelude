#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9ef0c09f

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../prelude-source/Data/Serialize/Put.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Serialize.Put: a monad for encoding binary data (the cereal package).

It's Data.Binary.Put's PutM, with functions that turn ways to write elements
(Putters) into ways to write containers of them:

    runPut(putListOf(putWord16be)([1, 2])) == b"\0\0\0\0\0\0\0\x02\0\x01\0\x02"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.Data.Array import Array  #13 (line in Coconut source)
from prelude.Data.Array import bounds  #13 (line in Coconut source)
from prelude.Data.Array import elems  #13 (line in Coconut source)
from prelude.Data.Binary.Put import Put  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import PutM  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import asPutM  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import execPut  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import flush  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putBuilder  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putByteString  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInt16be  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInt16host  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInt16le  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInt32be  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInt32host  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInt32le  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInt64be  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInt64host  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInt64le  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInt8  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putInthost  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putLazyByteString  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putShortByteString  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWord16be  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWord16host  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWord16le  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWord32be  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWord32host  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWord32le  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWord64be  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWord64host  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWord64le  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWord8  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import putWordhost  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import runPut  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Binary.Put import runPutM  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #49 (line in Coconut source)
from prelude.Data.Sequence import Seq  #50 (line in Coconut source)
from prelude.Data.Tree import Tree  #51 (line in Coconut source)


#: type Putter a = a -> Put
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    Putter = _coconut.TypeAliasType("Putter", '_coconut.typing.Callable[[_coconut_typevar_A_0], Put]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    Putter = _coconut_type_alias('Putter', '_coconut.typing.Callable[[_coconut_typevar_A_0], Put]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #55 (line in Coconut source)


runPutLazy = runPut  #57 (line in Coconut source)
runPutMLazy = runPutM  #58 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #61 (line in Coconut source)

def runPutMBuilder(m: PutM[_coconut_typevar_A_1]) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, Builder]):  #61 (line in Coconut source)
    """
    runPutMBuilder :: PutM a -> (a, Builder)
    """  #64 (line in Coconut source)
    return (asPutM(m).result, execPut(m))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPutMBuilder)  #61 (line in Coconut source)


def _all(puts: _coconut.typing.Iterable[Put]) -> Put:  #68 (line in Coconut source)
    return reduce(  #68 (line in Coconut source)
        lambda a, b: a.__mappend__(asPutM(b)), puts, PutM.__mempty__())  #69 (line in Coconut source)


# Containers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #68 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #76 (line in Coconut source)

def putTwoOf(first: Putter[_coconut_typevar_A_2], second: Putter[_coconut_typevar_B_0]) -> Putter[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_0])]:  #76 (line in Coconut source)
    """
    putTwoOf :: Putter a -> Putter b -> Putter (a, b)
    """  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #80 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #80 (line in Coconut source)
            x = _coconut_sentinel  #80 (line in Coconut source)
            y = _coconut_sentinel  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #80 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #80 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_0[1]  #80 (line in Coconut source)
        if _coconut_match_kwargs:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)
        x = _coconut_match_set_name_x  #80 (line in Coconut source)
        y = _coconut_match_set_name_y  #80 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #80 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)
        return _coconut_tail_call_of(_all)([first(x), second(y)])  #80 (line in Coconut source)

    return _coconut_lambda_0  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putTwoOf)  #76 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #83 (line in Coconut source)

def putListOf(putter: Putter[_coconut_typevar_A_3]) -> Putter[_coconut.typing.Iterable[_coconut_typevar_A_3]]:  #83 (line in Coconut source)
    """
    putListOf :: Putter a -> Putter [a]
    -- how many there are, as a Word64, and then each one
    """  #87 (line in Coconut source)
    return lambda xs: _put_list(putter, list(xs))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putListOf)  #83 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def _put_list(putter: Putter[_coconut_typevar_A_4], xs: T.List[_coconut_typevar_A_4]) -> Put:  #91 (line in Coconut source)
    return _coconut_tail_call_of(_all)(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #91 (line in Coconut source)
        (lambda: [putWord64be(len(xs)),], lambda: map(putter, xs)))))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_list)  #91 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #96 (line in Coconut source)

def putIArrayOf(index: Putter[T.Any], elem: Putter[_coconut_typevar_E_0]) -> Putter[Array[_coconut_typevar_E_0]]:  #96 (line in Coconut source)
    """
    putIArrayOf :: (Ix i, IArray a e) => Putter i -> Putter e -> Putter (a i e)
    -- the bounds, and then a list
    """  #100 (line in Coconut source)
    return lambda arr: _all([putTwoOf(index, index)(bounds(arr)), putListOf(elem)(elems(arr))])  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putIArrayOf)  #96 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #104 (line in Coconut source)

def putTreeOf(putter: Putter[_coconut_typevar_A_5]) -> Putter[Tree[_coconut_typevar_A_5]]:  #104 (line in Coconut source)
    """
    putTreeOf :: Putter a -> Putter (Tree a)
    """  #107 (line in Coconut source)
    return lambda tree: _all([putter(tree.rootLabel), putListOf(putTreeOf(putter))(tree.subForest)])  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putTreeOf)  #104 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def putSeqOf(putter: Putter[_coconut_typevar_A_6]) -> Putter[Seq[_coconut_typevar_A_6]]:  #111 (line in Coconut source)
    """
    putSeqOf :: Putter a -> Putter (Seq a)
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(putListOf)(putter)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putSeqOf)  #111 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #118 (line in Coconut source)

def putMapOf(key: Putter[_coconut_typevar_K_0], value: Putter[_coconut_typevar_A_7]) -> Putter[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_7]]:  #118 (line in Coconut source)
    """
    putMapOf :: Putter k -> Putter a -> Putter (Map k a)
    -- a list of the pairs, in the order of their keys
    """  #122 (line in Coconut source)
    return lambda pairs: putListOf(putTwoOf(key, value))(sorted(pairs.items(), key=_coconut.operator.itemgetter((0))))  # type: ignore  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putMapOf)  #118 (line in Coconut source)


putIntMapOf = putMapOf  #126 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #129 (line in Coconut source)

def putSetOf(putter: Putter[_coconut_typevar_A_8]) -> Putter[T.AbstractSet[_coconut_typevar_A_8]]:  #129 (line in Coconut source)
    """
    putSetOf :: Putter a -> Putter (Set a)
    """  #132 (line in Coconut source)
    return lambda xs: putListOf(putter)(sorted(xs))  # type: ignore  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putSetOf)  #129 (line in Coconut source)


putIntSetOf = putSetOf  #136 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def _put_maybe(putter: T.Any, m: Maybe[T.Any]) -> Put:  #139 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #139 (line in Coconut source)
            if _coconut.isinstance(m, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(m, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #139 (line in Coconut source)
                pass  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                _coconut.match_must_be_total(m)  #139 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #141 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #141 (line in Coconut source)
            return putWord8(0)  #141 (line in Coconut source)
        if _coconut.isinstance(m, Just):  #142 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(m))[0]  #142 (line in Coconut source)
            return _all([putWord8(1), putter(x)])  #142 (line in Coconut source)


        raise _coconut.NotImplementedError  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('2 putter, m', {"putter": 'T.Any', "m": 'Maybe[T.Any]', "return": 'Put'})  #139 (line in Coconut source)
    def _put_maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not _coconut_match_check_0:  #141 (line in Coconut source)
            if _coconut_match_args_len == 2:  #141 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Nothing):  #141 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #141 (line in Coconut source)
                        _coconut_match_check_0 = None  #141 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Nothing, 'Nothing', 0, ())  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)

                return _coconut_tail_call_of(putWord8)(0)  #141 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("putter" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                _coconut_match_set_name_putter = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just):  #142 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_0 = True  #142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #142 (line in Coconut source)
                        _coconut_match_check_0 = None  #142 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                putter = _coconut_match_set_name_putter  #142 (line in Coconut source)
                x = _coconut_match_set_name_x  #142 (line in Coconut source)

                return _coconut_tail_call_of(_all)([putWord8(1), putter(x)])  #142 (line in Coconut source)



        if not _coconut_match_check_0:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_maybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #139 (line in Coconut source)




_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #145 (line in Coconut source)

def putMaybeOf(putter: Putter[_coconut_typevar_A_9]) -> Putter[Maybe[_coconut_typevar_A_9]]:  #145 (line in Coconut source)
    """
    putMaybeOf :: Putter a -> Putter (Maybe a)
    """  #148 (line in Coconut source)
    return _coconut_partial(_put_maybe, putter)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putMaybeOf)  #145 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _put_either(left: T.Any, right: T.Any, e: Either[T.Any, T.Any]) -> Put:  #152 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #152 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #152 (line in Coconut source)
                pass  #152 (line in Coconut source)
            else:  #152 (line in Coconut source)
                _coconut.match_must_be_total(e)  #152 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #154 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #154 (line in Coconut source)
            return _all([putWord8(0), left(_coconut_case_x_0)])  #154 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #155 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #155 (line in Coconut source)
            return _all([putWord8(1), right(_coconut_case_x_1)])  #155 (line in Coconut source)


        raise _coconut.NotImplementedError  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('3 left, right, e', {"left": 'T.Any', "right": 'T.Any', "e": 'Either[T.Any, T.Any]', "return": 'Put'})  #152 (line in Coconut source)
    def _put_either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        if not _coconut_match_check_1:  #154 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("left" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Left):  #154 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_1 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #154 (line in Coconut source)
                        _coconut_match_check_1 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, Left, 'Left', 1, ())  #154 (line in Coconut source)
            if _coconut_match_check_1:  #154 (line in Coconut source)
                left = _coconut_match_set_name_left  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)

                return _coconut_tail_call_of(_all)([putWord8(0), left(x)])  #154 (line in Coconut source)

        if not _coconut_match_check_1:  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("right" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_args[1]  #155 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Right):  #155 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_1 = True  #155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #155 (line in Coconut source)
                        _coconut_match_check_1 = None  #155 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Right, 'Right', 1, ())  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                right = _coconut_match_set_name_right  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)

                return _coconut_tail_call_of(_all)([putWord8(1), right(x)])  #155 (line in Coconut source)



        if not _coconut_match_check_1:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_either', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #152 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #158 (line in Coconut source)

def putEitherOf(left: Putter[_coconut_typevar_A_10], right: Putter[_coconut_typevar_B_1]) -> Putter[Either[_coconut_typevar_A_10, _coconut_typevar_B_1]]:  #158 (line in Coconut source)
    """
    putEitherOf :: Putter a -> Putter b -> Putter (Either a b)
    """  #161 (line in Coconut source)
    return _coconut_partial(_put_either, left, right)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putEitherOf)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def putNested(putSize: Putter[int], m: Put) -> Put:  #165 (line in Coconut source)
    """
    putNested :: Putter Int -> Put -> Put
    -- the size of what m writes, and then that
    """  #169 (line in Coconut source)
    _coconut_where_bs_0 = runPut(m)  #171 (line in Coconut source)


    return _coconut_tail_call_of(_all)([putSize(len(_coconut_where_bs_0)), putByteString(_coconut_where_bs_0)])  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(putNested)  #165 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "Put",  #175 (line in Coconut source)
    "PutM",  #176 (line in Coconut source)
    "Putter",  #177 (line in Coconut source)
    "runPut",  #178 (line in Coconut source)
    "runPutM",  #179 (line in Coconut source)
    "runPutLazy",  #180 (line in Coconut source)
    "runPutMLazy",  #181 (line in Coconut source)
    "runPutMBuilder",  #182 (line in Coconut source)
    "putBuilder",  #183 (line in Coconut source)
    "execPut",  #184 (line in Coconut source)
    "flush",  #185 (line in Coconut source)
    "putWord8",  #186 (line in Coconut source)
    "putInt8",  #187 (line in Coconut source)
    "putByteString",  #188 (line in Coconut source)
    "putLazyByteString",  #189 (line in Coconut source)
    "putShortByteString",  #190 (line in Coconut source)
    "putWord16be",  #191 (line in Coconut source)
    "putWord32be",  #192 (line in Coconut source)
    "putWord64be",  #193 (line in Coconut source)
    "putInt16be",  #194 (line in Coconut source)
    "putInt32be",  #195 (line in Coconut source)
    "putInt64be",  #196 (line in Coconut source)
    "putWord16le",  #197 (line in Coconut source)
    "putWord32le",  #198 (line in Coconut source)
    "putWord64le",  #199 (line in Coconut source)
    "putInt16le",  #200 (line in Coconut source)
    "putInt32le",  #201 (line in Coconut source)
    "putInt64le",  #202 (line in Coconut source)
    "putWordhost",  #203 (line in Coconut source)
    "putWord16host",  #204 (line in Coconut source)
    "putWord32host",  #205 (line in Coconut source)
    "putWord64host",  #206 (line in Coconut source)
    "putInthost",  #207 (line in Coconut source)
    "putInt16host",  #208 (line in Coconut source)
    "putInt32host",  #209 (line in Coconut source)
    "putInt64host",  #210 (line in Coconut source)
    "putTwoOf",  #211 (line in Coconut source)
    "putListOf",  #212 (line in Coconut source)
    "putIArrayOf",  #213 (line in Coconut source)
    "putSeqOf",  #214 (line in Coconut source)
    "putTreeOf",  #215 (line in Coconut source)
    "putMapOf",  #216 (line in Coconut source)
    "putIntMapOf",  #217 (line in Coconut source)
    "putSetOf",  #218 (line in Coconut source)
    "putIntSetOf",  #219 (line in Coconut source)
    "putMaybeOf",  #220 (line in Coconut source)
    "putEitherOf",  #221 (line in Coconut source)
    "putNested"]  #222 (line in Coconut source)
