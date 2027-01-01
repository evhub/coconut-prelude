#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x93132f41

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Effectful/Provider.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Effectful.Provider (from the effectful-core package): an effect that runs
another effect's handler, given an input for it, so that which handler it is
can be decided elsewhere.

    @do
    async def action() -> Eff[Unit]:
        await provideWith_(Write, "in.txt", Write_("hi"))
        return provideWith_(Write, "out.txt", Write_("bye"))

    runProvider_(Write, path => interpret_$(Write, op => ...), action())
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)


from prelude.Effectful.Dispatch.Dynamic import interpret  #17 (line in Coconut source)
from prelude.Effectful.Internal import Action  #18 (line in Coconut source)
from prelude.Effectful.Internal import Eff  #18 (line in Coconut source)
from prelude.Effectful.Internal import Effect  #18 (line in Coconut source)
from prelude.Effectful.Internal import LocalEnv  #18 (line in Coconut source)
from prelude.Effectful.Internal import keyOf  #18 (line in Coconut source)
from prelude.Effectful.Internal import runIn  #18 (line in Coconut source)
from prelude.Effectful.Internal import send  #18 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    _Runner = _coconut.TypeAliasType("_Runner", '_coconut.typing.Callable[[Eff[T.Any]], Eff[T.Any]]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _Runner = _coconut_type_alias('_Runner', '_coconut.typing.Callable[[Eff[T.Any]], Eff[T.Any]]', _coconut.globals())  #20 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
class Provider(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    data Provider (e :: Effect) (input :: Type) (f :: Type -> Type) :: Effect where
        ProvideWith :: input -> Eff (e : es) a -> Provider e input f (Eff es) (f a)
    """  #27 (line in Coconut source)


class ProvideWith(_coconut.NamedTuple("ProvideWith", [("effect", 'T.Any'), ("input", 'T.Any'), ("action", 'Action[T.Any]')]),  #30 (line in Coconut source)
    Provider[T.Any]):  #34 (line in Coconut source)
    """
    ProvideWith :: input -> Eff (e : es) a -> Provider e input f (Eff es) (f a)
    """  #37 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('effect', 'input', 'action')  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        effect: T.Any  #30 (line in Coconut source)
        input: T.Any  #30 (line in Coconut source)
        action: Action[T.Any]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (effect, input, action,) = _coconut.data_field_getters(3)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #30 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #30 (line in Coconut source)
        __iter_getitem__ = None  #30 (line in Coconut source)

    def __operation__(self) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #39 (line in Coconut source)
        return ((keyOf(self.effect), Provider), self)  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('effect', 'input', 'action'))  #39 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def runProvider(  #42 (line in Coconut source)
    effect: T.Any,  #43 (line in Coconut source)
    provider: _coconut.typing.Callable[[T.Any], _Runner],  #44 (line in Coconut source)
    m: Action[T.Any]  #45 (line in Coconut source)
    ) -> Eff[T.Any]:  #46 (line in Coconut source)
    """
    runProvider :: HasCallStack => (forall r. input -> Eff (e : es) r -> Eff es (f r)) -> Eff (Provider e input f : es) a -> Eff es a
    -- provider makes the effect's handler (something that runs actions, like
    --  interpret_$(effect, ...)) out of an input
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(  #52 (line in Coconut source)
        (keyOf(effect), Provider),  #53 (line in Coconut source)
        lambda env, op: _provide(keyOf(effect), provider(op.input), env, op.action),  #54 (line in Coconut source)
        m)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProvider)  #42 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def _provide(key: T.Any, run: _Runner, env: LocalEnv, action: T.Any) -> Eff[T.Any]:  #59 (line in Coconut source)
    # (the action has the effects from where it was sent, and the one that it's provided with)
    return _coconut_tail_call_of(run)(Eff(lambda here: runIn(_coconut_frozendict({**env.localEnv, key: here[key]}), action)))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_provide)  #59 (line in Coconut source)


runProvider_ = runProvider  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def provideWith(effect: T.Any, input_: T.Any, m: Action[T.Any]) -> Eff[T.Any]:  #67 (line in Coconut source)
    """
    provideWith :: (HasCallStack, Provider e input f :> es) => input -> Eff (e : es) a -> Eff es (f a)
    -- runs an action, with the handler for an input
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(send)(ProvideWith(effect, input_, m))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(provideWith)  #67 (line in Coconut source)


provideWith_ = provideWith  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def provide(effect: T.Any, m: Action[T.Any]) -> Eff[T.Any]:  #78 (line in Coconut source)
    """
    provide :: (HasCallStack, Provider e () f :> es) => Eff (e : es) a -> Eff es (f a)
    -- provideWith, for a handler that doesn't need an input
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(provideWith)(effect, (), m)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(provide)  #78 (line in Coconut source)


provide_ = provide  #86 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "Provider",  #90 (line in Coconut source)
    "ProvideWith",  #91 (line in Coconut source)
    "runProvider",  #92 (line in Coconut source)
    "runProvider_",  #93 (line in Coconut source)
    "provideWith",  #94 (line in Coconut source)
    "provideWith_",  #95 (line in Coconut source)
    "provide",  #96 (line in Coconut source)
    "provide_"]  #97 (line in Coconut source)
