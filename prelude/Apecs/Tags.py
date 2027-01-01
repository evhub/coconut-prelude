#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2f2886da

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Apecs/Tags.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Apecs.Tags: which components entities have. A component's tag is its type,
so there's nothing to generate for a world. Components that are the same for
all entities, or none, aren't counted: those with a Global store.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Apecs.Core import acting  #9 (line in Coconut source)
from prelude.Apecs.Core import asking  #9 (line in Coconut source)
from prelude.Apecs.Core import Entity  #9 (line in Coconut source)
from prelude.Apecs.Core import Store  #9 (line in Coconut source)
from prelude.Apecs.Core import System  #9 (line in Coconut source)
from prelude.Apecs.Core import World  #9 (line in Coconut source)
from prelude.Apecs.Stores import Global  #10 (line in Coconut source)
from prelude.Apecs.Stores import ReadOnly  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    def _of_entities(store: Store) -> bool:  #14 (line in Coconut source)
        """Whether a store's components belong to entities."""  #14 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Global, _coconut.typing.cast(Global, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #17 (line in Coconut source)
        if _coconut.is_instance(store, _coconut_case_instance_0):  #17 (line in Coconut source)
            return False  #17 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ReadOnly, _coconut.typing.cast(ReadOnly, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #18 (line in Coconut source)
        if _coconut.is_instance(store, _coconut_case_instance_1):  #18 (line in Coconut source)
            return False  #18 (line in Coconut source)
        return True  #19 (line in Coconut source)


else:  #14 (line in Coconut source)
    @_coconut_match_params('1 store', {"store": 'Store', "return": 'bool'})  #14 (line in Coconut source)
    def _of_entities(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #14 (line in Coconut source)
        """Whether a store's components belong to entities."""  #14 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #14 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #14 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #14 (line in Coconut source)
        if not _coconut_match_check_0:  #17 (line in Coconut source)
            if _coconut_match_args_len == 1:  #17 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Global):  #17 (line in Coconut source)
                    if not _coconut_match_kwargs:  #17 (line in Coconut source)
                        _coconut_match_check_0 = True  #17 (line in Coconut source)
            if _coconut_match_check_0:  #17 (line in Coconut source)

                return False  #17 (line in Coconut source)

        if not _coconut_match_check_0:  #18 (line in Coconut source)
            if _coconut_match_args_len == 1:  #18 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], ReadOnly):  #18 (line in Coconut source)
                    if not _coconut_match_kwargs:  #18 (line in Coconut source)
                        _coconut_match_check_0 = True  #18 (line in Coconut source)
            if _coconut_match_check_0:  #18 (line in Coconut source)

                return False  #18 (line in Coconut source)

        if not _coconut_match_check_0:  #19 (line in Coconut source)
            if _coconut_match_args_len == 1:  #19 (line in Coconut source)
                if not _coconut_match_kwargs:  #19 (line in Coconut source)
                    _coconut_match_check_0 = True  #19 (line in Coconut source)
            if _coconut_match_check_0:  #19 (line in Coconut source)

                return True  #19 (line in Coconut source)



        if _coconut_match_check_0 is False:  #14 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _of_entities', _coconut_match_args, _coconut_match_kwargs)  #14 (line in Coconut source)




def _stores(world: World) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, Store])]:  #22 (line in Coconut source)
    return ((tp, store) for tp, store in world.stores.items() if _of_entities(store))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stores)  #22 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def entityTags(ety: Entity) -> System[T.List[T.Any]]:  #26 (line in Coconut source)
    """
    entityTags :: HasTags w m => Entity -> SystemT w m [WTag w]
    -- the types of the components that an entity has, in the world's order
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(asking)(lambda world: [  #31 (line in Coconut source)
        tp for tp, store in _stores(world) if store.__explExists__(ety.unEntity)])  #32 (line in Coconut source)


#: countWorldComponents :: SystemT World m [(WorldTag, Int)]
#: -- how many entities have each type of component
if not TYPE_CHECKING: _coconut_lazy_annotate_def(entityTags)  #26 (line in Coconut source)


countComponents: System[T.Mapping[T.Any, int]] = asking(lambda world: frozendict(  #38 (line in Coconut source)
    ((tp, len(store.__explMembers__())) for tp, store in _stores(world))))  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)

#: -- every entity that has any component, in order
allEntities: System[T.List[Entity]] = asking(lambda world: [  #43 (line in Coconut source)
    Entity(ety) for ety in sorted({  #44 (line in Coconut source)
        ety for _, store in _stores(world) for ety in store.__explMembers__()})])  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def destroyAll(ety: Entity) -> System[Unit]:  #50 (line in Coconut source)
    """
    -- takes away every component that an entity has, as destroy does for
    --  what Haskell's makeWorldDestructible makes
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(acting)(lambda world: consume(  #55 (line in Coconut source)
        (store.__explDestroy__(ety.unEntity) for _, store in _stores(world))))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroyAll)  #50 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def countCombinations(  #60 (line in Coconut source)
    entities: _coconut.typing.Iterable[Entity]  #61 (line in Coconut source)
    ) -> System[T.Mapping[T.FrozenSet[T.Any], int]]:  #62 (line in Coconut source)
    """
    countCombinations :: (HasTags w m, Enum (WTag w), Ord (WTag w))
        => IntSet -> SystemT w m (Map (Set (WTag w)) Int)
    -- how many of the entities have each set of components
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(asking)(lambda world: frozendict(mapreduce(  #68 (line in Coconut source)
        lambda ety: (  #69 (line in Coconut source)
            frozenset(  #70 (line in Coconut source)
                (tp for tp, store in _stores(world) if store.__explExists__(ety.unEntity))),  #71 (line in Coconut source)
            1),  #73 (line in Coconut source)
        entities,  #75 (line in Coconut source)
        reduce_func=(_coconut.operator.add))))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countCombinations)  #60 (line in Coconut source)


__all__ = [  #80 (line in Coconut source)
    "entityTags",  #81 (line in Coconut source)
    "countComponents",  #82 (line in Coconut source)
    "allEntities",  #83 (line in Coconut source)
    "destroyAll",  #84 (line in Coconut source)
    "countCombinations"]  #85 (line in Coconut source)
