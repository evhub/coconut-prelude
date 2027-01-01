#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x55abc1cd

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Effectful/Labeled/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Effectful.Labeled (from the effectful-core package): giving effects labels,
to have two of the same one.

    @do
    async def count() -> Eff[Unit]:
        await labeled("ups", modify(.+1))
        return labeled("downs", modify(.-1))

    count() |> runLabeled$("ups", execState$(0)) |> runLabeled$("downs", execState$(0))

Effectful.Labeled.State and the like have functions that take the label first.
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.types import error  #17 (line in Coconut source)
from prelude.Effectful.Internal import Action  #18 (line in Coconut source)
from prelude.Effectful.Internal import Eff  #18 (line in Coconut source)
from prelude.Effectful.Internal import Effect  #18 (line in Coconut source)
from prelude.Effectful.Internal import Env  #18 (line in Coconut source)
from prelude.Effectful.Internal import changingEnv  #18 (line in Coconut source)
from prelude.Effectful.Internal import runIn  #18 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    _Runner = _coconut.TypeAliasType("_Runner", '_coconut.typing.Callable[[Eff[T.Any]], Eff[T.Any]]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _Runner = _coconut_type_alias('_Runner', '_coconut.typing.Callable[[Eff[T.Any]], Eff[T.Any]]', _coconut.globals())  #20 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_Labeled(_coconut.typing.Tuple['T.Any', 'Effect[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('label', 'op')  #23 (line in Coconut source)
        def __new__(cls, label: 'T.Any', op: 'Effect[_coconut_typevar_A_0]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def label(self) -> 'T.Any':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def op(self) -> 'Effect[_coconut_typevar_A_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_Labeled(_coconut.NamedTuple("Labeled", [("label", 'T.Any'), ("op", 'Effect[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class Labeled(_coconut_data_fields_Labeled[_coconut_typevar_A_0], Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    newtype Labeled (label :: k) (e :: Effect) :: Effect where
        Labeled :: e m a -> Labeled label e m a
    -- an operation, for the handler with a label
    """  #28 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('label', 'op')  #23 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        label: T.Any  #23 (line in Coconut source)
        op: Effect[_coconut_typevar_A_0]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, op,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #23 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #23 (line in Coconut source)
        __iter_getitem__ = None  #23 (line in Coconut source)

    def __operation__(self) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #30 (line in Coconut source)
        _coconut_where_key_0, _coconut_where_op_0 = self.op.__operation__()  #31 (line in Coconut source)


        return ((self.label, _coconut_where_key_0), _coconut_where_op_0)  #30 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'op'))  #31 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def runLabeled(label: T.Any, run: _Runner, m: Action[T.Any]) -> Eff[T.Any]:  #34 (line in Coconut source)
    """
    runLabeled :: HasCallStack => (Eff (e : es) a -> Eff es b) -> Eff (Labeled label e : es) a -> Eff es b
    -- gives the effects that run handles a label
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda env: runIn(env, run(Eff(lambda inside: runIn(_relabeled(label, env, inside), m)))))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLabeled)  #34 (line in Coconut source)


def _relabeled(label: T.Any, outside: Env, inside: Env) -> Env:  #42 (line in Coconut source)
    return _coconut_frozendict({**outside,  #43 (line in Coconut source)
        **{(label, key): x for key, x in inside.items() if outside.get(key) is not x}})  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relabeled)  #42 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def labeled(label: T.Any, m: Action[T.Any]) -> Eff[T.Any]:  #49 (line in Coconut source)
    """
    labeled :: (HasCallStack, Labeled label e :> es) => Eff (e : es) a -> Eff es a
    -- runs an action with the effects that have a label, as if they didn't
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(changingEnv)(lambda env: _coconut_frozendict({**env, **_labeled(label, env)}), m)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labeled)  #49 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _labeled(label: T.Any, env: Env) -> T.Mapping[T.Any, T.Any]:  #57 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        return {key[1]: x for key, x in env.items() if (_coconut.isinstance)(key, tuple) and key[0] == label} or error(  #58 (line in Coconut source)
            f"There is no handler labeled {label!r} in the context")  #59 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_tail_operand_0 = {key[1]: x for key, x in env.items() if (_coconut.isinstance)(key, tuple) and key[0] == label}  #58 (line in Coconut source)
        if _coconut_tail_operand_0:  #58 (line in Coconut source)
            return _coconut_tail_operand_0  #58 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #58 (line in Coconut source)
            f"There is no handler labeled {label!r} in the context")  #59 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labeled)  #57 (line in Coconut source)


__all__ = [  #63 (line in Coconut source)
    "Labeled",  #64 (line in Coconut source)
    "runLabeled",  #65 (line in Coconut source)
    "labeled"]  #66 (line in Coconut source)
