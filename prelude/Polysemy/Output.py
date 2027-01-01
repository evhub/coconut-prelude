#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xebd5242e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Polysemy/Output.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.Output (from the polysemy package): an effect for giving values to
something, one at a time.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.foldable import foldr  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  #12 (line in Coconut source)
from prelude.Data.IORef import IORef  #13 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #13 (line in Coconut source)
from prelude.Data.IORef import newIORef  #13 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #14 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #14 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #14 (line in Coconut source)
from prelude.Polysemy.Internal import embed  #14 (line in Coconut source)
from prelude.Polysemy.Internal import interpret  #14 (line in Coconut source)
from prelude.Polysemy.Internal import send  #14 (line in Coconut source)
from prelude.Polysemy.Internal import stateful  #14 (line in Coconut source)


class Output(_coconut.NamedTuple("Output", [("value", 'T.Any')]), Effect[Unit]):  #25 (line in Coconut source)
    """
    data Output o m a where
        Output :: o -> Output o m ()
    """  #29 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('value',)  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        value: T.Any  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #25 (line in Coconut source)

@_coconut_tco  #32 (line in Coconut source)
def output(value: T.Any) -> Sem[Unit]:  #32 (line in Coconut source)
    """
    output :: Member (Output o) r => o -> Sem r ()
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(send)(Output(value))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(output)  #32 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def runOutputList(m: Action[_coconut_typevar_A_0]) -> Sem[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut_typevar_A_0])]:  #39 (line in Coconut source)
    """
    runOutputList :: forall o r a. Sem (Output o ': r) a -> Sem r ([o], a)
    """  #42 (line in Coconut source)
    # (the values are kept as (last, (the one before it, … None)))
    if TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(([*unfold(ident, values),][::-1], x)) for [values, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #46 (line in Coconut source)
    else:  #44 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #44 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_set_name_values = _coconut.unmatched  #44 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #44 (line in Coconut source)
                values = _coconut.unmatched  #46 (line in Coconut source)
                x = _coconut.unmatched  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #44 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #44 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)
            _coconut_match_set_name_values = _coconut_match_temp_0[0]  #44 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #44 (line in Coconut source)
            if _coconut_match_kwargs:  #44 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)
            values = _coconut_match_set_name_values  #44 (line in Coconut source)
            x = _coconut_match_set_name_x  #44 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #44 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((values, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #44 (line in Coconut source)
            return ([*unfold(ident, values),][::-1], x)  #46 (line in Coconut source)

    return _coconut_tail_call_of(stateful(  #44 (line in Coconut source)
        Output, lambda op, before: Sem.__pure__(((op.value, before), ())), None, m  #45 (line in Coconut source)
        ).__fmap__)(((lambda _coconut_lambda_arg_0: ([(([*unfold(ident, values),][::-1], x)) for [values, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runOutputList)  #39 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def runOutputMonoid(func: _coconut.typing.Callable[[T.Any], T.Any], m: Action[_coconut_typevar_A_1]) -> Sem[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_1])]:  #49 (line in Coconut source)
    """
    runOutputMonoid :: forall o m r a. Monoid m => (o -> m) -> Sem (Output o ': r) a -> Sem r (m, a)
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(stateful)(  #53 (line in Coconut source)
        Output,  #54 (line in Coconut source)
        lambda op, before: Sem.__pure__((mappend(before, func(op.value)), ())),  #55 (line in Coconut source)
        mempty,  #56 (line in Coconut source)
        m)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runOutputMonoid)  #49 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def runOutputMonoidAssocR(func: _coconut.typing.Callable[[T.Any], T.Any], m: Action[_coconut_typevar_A_2]) -> Sem[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_2])]:  #61 (line in Coconut source)
    """
    runOutputMonoidAssocR :: forall o m r a. Monoid m => (o -> m) -> Sem (Output o ': r) a -> Sem r (m, a)
    -- puts the monoid's values together from the right, which is faster for
    --  some of them
    """  #66 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((_from_right(func, values), x)) for [values, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #67 (line in Coconut source)
    else:  #67 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #67 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_set_name_values = _coconut.unmatched  #67 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #67 (line in Coconut source)
                values = _coconut.unmatched  #67 (line in Coconut source)
                x = _coconut.unmatched  #67 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #67 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #67 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #67 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)
            _coconut_match_set_name_values = _coconut_match_temp_1[0]  #67 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[1]  #67 (line in Coconut source)
            if _coconut_match_kwargs:  #67 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)
            values = _coconut_match_set_name_values  #67 (line in Coconut source)
            x = _coconut_match_set_name_x  #67 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #67 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((values, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #67 (line in Coconut source)
            return (_from_right(func, values), x)  #67 (line in Coconut source)

    return _coconut_tail_call_of(runOutputList(m).__fmap__)(((lambda _coconut_lambda_arg_0: ([((_from_right(func, values), x)) for [values, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runOutputMonoidAssocR)  #61 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _from_right(func: _coconut.typing.Callable[[T.Any], T.Any], values: _coconut.typing.Sequence[T.Any]) -> T.Any:  #70 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, rest: mappend(func(x), rest), mempty, values)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_right)  #70 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def runOutputMonoidIORef(  #74 (line in Coconut source)
    ref: IORef[T.Any],  #75 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #76 (line in Coconut source)
    m: Action[_coconut_typevar_A_3]  #77 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_3]:  #78 (line in Coconut source)
    """
    runOutputMonoidIORef :: forall o m r a. (Monoid m, Member (Embed IO) r) => IORef m -> (o -> m) -> Sem (Output o ': r) a -> Sem r a
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(  #82 (line in Coconut source)
        Output,  #83 (line in Coconut source)
        lambda op: embed(atomicModifyIORef(ref, lambda x: (mappend(x, func(op.value)), ()))),  #84 (line in Coconut source)
        m)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runOutputMonoidIORef)  #74 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def runOutputMonoidTVar(  #89 (line in Coconut source)
    tvar: TVar[T.Any],  #90 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #91 (line in Coconut source)
    m: Action[_coconut_typevar_A_4]  #92 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_4]:  #93 (line in Coconut source)
    """
    runOutputMonoidTVar :: forall o m r a. (Monoid m, Member (Embed IO) r) => TVar m -> (o -> m) -> Sem (Output o ': r) a -> Sem r a
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(  #97 (line in Coconut source)
        Output,  #98 (line in Coconut source)
        lambda op: embed(atomically(modifyTVar(tvar, lambda x: mappend(x, func(op.value))))),  #99 (line in Coconut source)
        m)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runOutputMonoidTVar)  #89 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def outputToIOMonoid(func: _coconut.typing.Callable[[T.Any], T.Any], m: Action[_coconut_typevar_A_5]) -> Sem[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_5])]:  #104 (line in Coconut source)
    """
    outputToIOMonoid :: forall o m r a. (Monoid m, Member (Embed IO) r) => (o -> m) -> Sem (Output o ': r) a -> Sem r (m, a)
    -- like runOutputMonoid, but nothing undoes what has been output
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(embed(newIORef(mempty)).__bind__)(lambda ref: runOutputMonoidIORef(ref, func, m).__bind__(  #109 (line in Coconut source)
        lambda x: embed(readIORef(ref)).__fmap__(lambda end: (end, x))))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputToIOMonoid)  #104 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def outputToIOMonoidAssocR(func: _coconut.typing.Callable[[T.Any], T.Any], m: Action[_coconut_typevar_A_6]) -> Sem[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_6])]:  #114 (line in Coconut source)
    """
    outputToIOMonoidAssocR :: forall o m r a. (Monoid m, Member (Embed IO) r) => (o -> m) -> Sem (Output o ': r) a -> Sem r (m, a)
    """  #117 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((_from_right(func, [*mappend([], values),]), x)) for [values, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #119 (line in Coconut source)
    else:  #118 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #118 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_set_name_values = _coconut.unmatched  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #118 (line in Coconut source)
                values = _coconut.unmatched  #119 (line in Coconut source)
                x = _coconut.unmatched  #119 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #118 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #118 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #118 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
            _coconut_match_set_name_values = _coconut_match_temp_2[0]  #118 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[1]  #118 (line in Coconut source)
            if _coconut_match_kwargs:  #118 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
            values = _coconut_match_set_name_values  #118 (line in Coconut source)
            x = _coconut_match_set_name_x  #118 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #118 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((values, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
            return (_from_right(func, [*mappend([], values),]), x)  #119 (line in Coconut source)

    return _coconut_tail_call_of(outputToIOMonoid(lambda x: [x,], m).__fmap__)(  #118 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((_from_right(func, [*mappend([], values),]), x)) for [values, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputToIOMonoidAssocR)  #114 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def ignoreOutput(m: Action[_coconut_typevar_A_7]) -> Sem[_coconut_typevar_A_7]:  #123 (line in Coconut source)
    """
    ignoreOutput :: Sem (Output o ': r) a -> Sem r a
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(Output, lambda _: pure(()), m)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreOutput)  #123 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def runOutputBatched(size: int, m: Action[_coconut_typevar_A_8]) -> Sem[_coconut_typevar_A_8]:  #130 (line in Coconut source)
    """
    runOutputBatched :: forall o r a. Member (Output [o]) r => Int -> Sem (Output o ': r) a -> Sem r a
    -- outputs lists of this many values at a time (or nothing, for 0)
    """  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _coconut_where_batching_0(op: Output, before: _coconut.typing.Sequence[T.Any]) -> Sem[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], Unit])]:  #142 (line in Coconut source)
        values = [*before, op.value]  #143 (line in Coconut source)
        if len(values) < size:  #146 (line in Coconut source)
            return _coconut_tail_call_of(Sem.__pure__)((values, ()))  #145 (line in Coconut source)
        return _coconut_tail_call_of(output(values).__fmap__)(const(([], ())))  #147 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_batching_0, None, lambda: {"Output": lambda: Output, "_coconut": lambda: _coconut, "T": lambda: T, "Sem": lambda: Sem, "Unit": lambda: Unit})  #142 (line in Coconut source)


    if TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_lambda_3 = (  #138 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #137 (line in Coconut source)
                    output(values) if values else Sem.__pure__(())  #138 (line in Coconut source)
                ).__fmap__(const(x))) for  #139 (line in Coconut source)
                [values, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #137 (line in Coconut source)
    else:  #135 (line in Coconut source)
        @_coconut_tco  #135 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #135 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_set_name_values = _coconut.unmatched  #135 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #135 (line in Coconut source)
                values = _coconut.unmatched  #135 (line in Coconut source)
                x = _coconut.unmatched  #135 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #135 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
            _coconut_match_set_name_values = _coconut_match_temp_3[0]  #135 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[1]  #135 (line in Coconut source)
            if _coconut_match_kwargs:  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((values, x))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
            values = _coconut_match_set_name_values  #135 (line in Coconut source)
            x = _coconut_match_set_name_x  #135 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #135 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((values, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
            return _coconut_tail_call_of((output(values) if values else Sem.__pure__(())  #138 (line in Coconut source)
                    ).__fmap__)(const(x))  #139 (line in Coconut source)

    if size == 0:  #135 (line in Coconut source)
        return _coconut_tail_call_of(ignoreOutput)(m)  #135 (line in Coconut source)
    return _coconut_tail_call_of(stateful(Output, _coconut_where_batching_0, [], m).__bind__)(  #136 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([((  #137 (line in Coconut source)
                output(values) if values else Sem.__pure__(())  #138 (line in Coconut source)
            ).__fmap__(const(x))) for  #139 (line in Coconut source)
            [values, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runOutputBatched)  #130 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def runOutputSem(func: _coconut.typing.Callable[[T.Any], Action[Unit]], m: Action[_coconut_typevar_A_9]) -> Sem[_coconut_typevar_A_9]:  #151 (line in Coconut source)
    """
    runOutputSem :: forall o r a. (o -> Sem r ()) -> Sem (Output o ': r) a -> Sem r a
    -- does an action with each output
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(Output, lambda op: func(op.value), m)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runOutputSem)  #151 (line in Coconut source)


__all__ = [  #159 (line in Coconut source)
    "Output",  #160 (line in Coconut source)
    "output",  #161 (line in Coconut source)
    "runOutputList",  #162 (line in Coconut source)
    "runOutputMonoid",  #163 (line in Coconut source)
    "runOutputMonoidAssocR",  #164 (line in Coconut source)
    "runOutputMonoidIORef",  #165 (line in Coconut source)
    "runOutputMonoidTVar",  #166 (line in Coconut source)
    "outputToIOMonoid",  #167 (line in Coconut source)
    "outputToIOMonoidAssocR",  #168 (line in Coconut source)
    "ignoreOutput",  #169 (line in Coconut source)
    "runOutputBatched",  #170 (line in Coconut source)
    "runOutputSem"]  #171 (line in Coconut source)
