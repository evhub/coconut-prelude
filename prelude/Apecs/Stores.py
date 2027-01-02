#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc34a137b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Apecs/Stores.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Apecs.Stores: where components are kept. Each of these takes the type of
component last, as Apecs.Core's component wants it: Map, or Cache$(100, Map).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

from prelude import Just  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import error  #8 (line in Coconut source)
from prelude import Maybe  #8 (line in Coconut source)
from prelude.Apecs.Core import acting  #9 (line in Coconut source)
from prelude.Apecs.Core import Entity  #9 (line in Coconut source)
from prelude.Apecs.Core import Store  #9 (line in Coconut source)
from prelude.Apecs.Core import System  #9 (line in Coconut source)
from prelude.Apecs.Core import World  #9 (line in Coconut source)
from prelude.base.classes import mempty_as  #10 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Data.IORef import IORef  #13 (line in Coconut source)
from prelude.Data.IORef import newIORef  #13 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def _name(tp: T.Any) -> str:  #16 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(tp, "__name__", str(tp))  #16 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #16 (line in Coconut source)


class Map(Store):  #19 (line in Coconut source)
    """
    newtype Map c = Map (IORef (IntMap c))
    -- any number of entities have one. Its entities are in order when a
    --  system goes through them.
    """  #24 (line in Coconut source)
    cachable = True  #25 (line in Coconut source)

    def __init__(self, tp: T.Any) -> None:  #27 (line in Coconut source)
        self.component = tp  #28 (line in Coconut source)
        self.contents: T.Dict[int, T.Any] = {}  #29 (line in Coconut source)


    def shown(self) -> str:  #31 (line in Coconut source)
        return f"the Map of {_name(self.component)}"  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __explGet__(self, ety: int) -> T.Any:  #33 (line in Coconut source)
        if ety in self.contents:  #34 (line in Coconut source)
            return self.contents[ety]  #34 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #34 (line in Coconut source)
                f"Reading non-existent Map component {_name(self.component)} for entity {ety}")  #35 (line in Coconut source)


    def __explExists__(self, ety: int) -> bool:  #39 (line in Coconut source)
        return ety in self.contents  #39 (line in Coconut source)


    def __explSet__(self, ety: int, x: T.Any) -> None:  #41 (line in Coconut source)
        self.contents[ety] = x  # NOQA (stores are what changes)  #42 (line in Coconut source)


    def __explDestroy__(self, ety: int) -> None:  #44 (line in Coconut source)
        self.contents.pop(ety, None)  # NOQA (a store)  #45 (line in Coconut source)


    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #47 (line in Coconut source)
        return sorted(self.contents)  #47 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #47 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)

class Unique(Store):  #50 (line in Coconut source)
    """
    newtype Unique c = Unique (IORef (Maybe (Int, c)))
    -- at most one entity has one: giving it to another takes it away from
    --  the first
    """  #55 (line in Coconut source)

    def __init__(self, tp: T.Any) -> None:  #57 (line in Coconut source)
        self.component = tp  #58 (line in Coconut source)
        self.owner: Maybe[(_coconut.typing.Tuple[int, T.Any])] = nothing  #59 (line in Coconut source)


    def shown(self) -> str:  #61 (line in Coconut source)
        return f"the Unique {_name(self.component)}"  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __explGet__(self, ety: int) -> T.Any:  #63 (line in Coconut source)
        _coconut_case_match_to_0 = self.owner  #63 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #64 (line in Coconut source)
            x = _coconut.unmatched  #64 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #64 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #64 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #64 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #64 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[1]  #64 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #64 (line in Coconut source)
        if _coconut_case_match_check_0:  #64 (line in Coconut source)
            x = _coconut_match_set_name_x  #64 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #64 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((_, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
            return x  #64 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #65 (line in Coconut source)
            f"Reading non-existent Unique component {_name(self.component)} for entity {ety}")  #66 (line in Coconut source)


    def __explExists__(self, ety: int) -> bool:  #69 (line in Coconut source)
        _coconut_case_match_to_1 = self.owner  #69 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #70 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #70 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #70 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #70 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2) and (_coconut_match_temp_3[0] == ety):  #70 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #70 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #70 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((==ety, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #70 (line in Coconut source)
            return True  #70 (line in Coconut source)
        return False  #71 (line in Coconut source)


    def __explSet__(self, ety: int, x: T.Any) -> None:  #73 (line in Coconut source)
        self.owner = Just((ety, x))  # NOQA (stores are what changes)  #74 (line in Coconut source)


    def __explDestroy__(self, ety: int) -> None:  #76 (line in Coconut source)
        if self.__explExists__(ety):  #77 (line in Coconut source)
            self.owner = nothing  # NOQA (stores are what changes)  #78 (line in Coconut source)


    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #80 (line in Coconut source)
        _coconut_case_match_to_2 = self.owner  #80 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_match_set_name_ety = _coconut.unmatched  #81 (line in Coconut source)
            ety = _coconut.unmatched  #81 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #81 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #81 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_temp_4[0]  #81 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #81 (line in Coconut source)
                    _coconut_match_set_name_ety = _coconut_match_temp_5[0]  #81 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #81 (line in Coconut source)
        if _coconut_case_match_check_2:  #81 (line in Coconut source)
            ety = _coconut_match_set_name_ety  #81 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #81 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((ety, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #81 (line in Coconut source)
            return [ety,]  #81 (line in Coconut source)
        return []  #82 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #82 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #82 (line in Coconut source)

class Global(Store):  #85 (line in Coconut source)
    """
    newtype Global c = Global (IORef c)
    -- one that all entities share, which starts as the component's mempty:
    --  the time, or a score. get(Time) reads it, for any entity will do.
    """  #90 (line in Coconut source)

    def __init__(self, tp: T.Any) -> None:  #92 (line in Coconut source)
        self.component = tp  #93 (line in Coconut source)
        self.contents: IORef[T.Any] = unIO(newIORef(mempty_as(tp)))  #94 (line in Coconut source)


    def shown(self) -> str:  #96 (line in Coconut source)
        return f"the Global {_name(self.component)}"  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __explGet__(self, ety: int) -> T.Any:  #98 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(readIORef(self.contents))  #98 (line in Coconut source)


    def __explExists__(self, ety: int) -> bool:  #100 (line in Coconut source)
        return True  #100 (line in Coconut source)


    def __explSet__(self, ety: int, x: T.Any) -> None:  #102 (line in Coconut source)
        unIO(writeIORef(self.contents, x))  #103 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #103 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

class Cache(Store):  #106 (line in Coconut source)
    """
    data Cache (n :: Nat) s
    -- a store of a fixed size (the next power of two) in front of another,
    --  which gets a component once something else needs its place. A dict is
    --  as fast as a cache already, so it's only worth it for a store that's
    --  slow: Cache$(1000, OnDisk). UCache and SCache, whose components are
    --  unboxed, have nothing to add to that.
    """  #114 (line in Coconut source)
    cachable = True  #115 (line in Coconut source)

    def __init__(self, size: int, inner: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> None:  #117 (line in Coconut source)
        self.inner = inner(tp)  #118 (line in Coconut source)
        if not self.inner.cachable:  #119 (line in Coconut source)
            raise TypeError(f"can't put a Cache in front of {self.inner.shown()}")  #120 (line in Coconut source)
        self.mask = (1 << (size - 1).bit_length()) - 1  #121 (line in Coconut source)
        #: the entity and the component in each place
        self.places: T.Dict[int, (_coconut.typing.Tuple[int, T.Any])] = {}  #123 (line in Coconut source)


    def shown(self) -> str:  #125 (line in Coconut source)
        return f"a Cache of {self.inner.shown()}"  #125 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def _cached(self, ety: int) -> Maybe[T.Any]:  #127 (line in Coconut source)
        _coconut_case_match_to_3 = self.places.get(ety & self.mask)  #127 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #128 (line in Coconut source)
        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #128 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #128 (line in Coconut source)
            x = _coconut.unmatched  #128 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2) and (_coconut_case_match_to_3[0] == ety):  #128 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_3[1]  #128 (line in Coconut source)
            _coconut_case_match_check_3 = True  #128 (line in Coconut source)
        if _coconut_case_match_check_3:  #128 (line in Coconut source)
            x = _coconut_match_set_name_x  #128 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #128 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==ety, x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #128 (line in Coconut source)
            return _coconut_tail_call_of(Just)(x)  #128 (line in Coconut source)
        return nothing  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __explGet__(self, ety: int) -> T.Any:  #131 (line in Coconut source)
        _coconut_case_match_to_4 = self._cached(ety)  #131 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #132 (line in Coconut source)
            x = _coconut.unmatched  #132 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #132 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #132 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6[0]  #132 (line in Coconut source)
                _coconut_case_match_check_4 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_4:  #132 (line in Coconut source)
            x = _coconut_match_set_name_x  #132 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #132 (line in Coconut source)
            return x  #132 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explGet__)(ety)  #133 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __explExists__(self, ety: int) -> bool:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            return (isinstance)(self._cached(ety), Just) or self.inner.__explExists__(ety)  #136 (line in Coconut source)
        else:  #136 (line in Coconut source)
            _coconut_tail_operand_0 = (isinstance)(self._cached(ety), Just)  #136 (line in Coconut source)
            if _coconut_tail_operand_0:  #136 (line in Coconut source)
                return _coconut_tail_operand_0  #136 (line in Coconut source)
            return _coconut_tail_call_of(self.inner.__explExists__)(ety)  #136 (line in Coconut source)



    def __explSet__(self, ety: int, x: T.Any) -> None:  #138 (line in Coconut source)
        _coconut_case_match_to_5 = self.places.get(ety & self.mask)  #139 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #140 (line in Coconut source)
        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #140 (line in Coconut source)
            _coconut_match_set_name_other = _coconut.unmatched  #140 (line in Coconut source)
            _coconut_match_set_name_old = _coconut.unmatched  #140 (line in Coconut source)
            other = _coconut.unmatched  #140 (line in Coconut source)
            old = _coconut.unmatched  #140 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #140 (line in Coconut source)
            _coconut_match_set_name_other = _coconut_case_match_to_5[0]  #140 (line in Coconut source)
            _coconut_match_set_name_old = _coconut_case_match_to_5[1]  #140 (line in Coconut source)
            _coconut_case_match_check_5 = True  #140 (line in Coconut source)
        if _coconut_case_match_check_5:  #140 (line in Coconut source)
            other = _coconut_match_set_name_other  #140 (line in Coconut source)
            old = _coconut_match_set_name_old  #140 (line in Coconut source)
        if _coconut_case_match_check_5 and not (other != ety):  #140 (line in Coconut source)
            _coconut_case_match_check_5 = False  #140 (line in Coconut source)

        if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #140 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (other, old)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                assert other != ety  #140 (line in Coconut source)
            self.inner.__explSet__(other, old)  #141 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #142 (line in Coconut source)
            pass  #143 (line in Coconut source)
        self.places[ety & self.mask] = (ety, x)  # NOQA (stores are what changes)  #144 (line in Coconut source)


    def __explDestroy__(self, ety: int) -> None:  #146 (line in Coconut source)
        if (isinstance)(self._cached(ety), Just):  #147 (line in Coconut source)
            self.places.pop(ety & self.mask)  # NOQA (a store)  #148 (line in Coconut source)
        self.inner.__explDestroy__(ety)  #149 (line in Coconut source)


    def __explMembers__(  #151 (line in Coconut source)
        self) -> _coconut.typing.Sequence[int]:  #152 (line in Coconut source)
        return [ety for _, (ety, _) in sorted(self.places.items(), key=_coconut.operator.itemgetter((0)))] + [  #153 (line in Coconut source)
            ety for ety in self.inner.__explMembers__()  #154 (line in Coconut source)
            if not (isinstance)(self._cached(ety), Just)]  #155 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #151 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #151 (line in Coconut source)

class ReadOnly(Store):  #159 (line in Coconut source)
    """
    newtype ReadOnly s = ReadOnly s
    -- a store that set and destroy don't change, only setReadOnly and
    --  destroyReadOnly: @component(ReadOnly$(Map))
    """  #164 (line in Coconut source)

    def __init__(self, inner: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> None:  #166 (line in Coconut source)
        self.inner = inner(tp)  #167 (line in Coconut source)


    def shown(self) -> str:  #169 (line in Coconut source)
        return f"{self.inner.shown()}, which is read-only"  #169 (line in Coconut source)


    @_coconut_tco  #171 (line in Coconut source)
    def __explGet__(self, ety: int) -> T.Any:  #171 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explGet__)(ety)  #171 (line in Coconut source)


    @_coconut_tco  #173 (line in Coconut source)
    def __explExists__(self, ety: int) -> bool:  #173 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explExists__)(ety)  #173 (line in Coconut source)


    @_coconut_tco  #175 (line in Coconut source)
    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #175 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explMembers__)()  #175 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #175 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #175 (line in Coconut source)

def _read_only(world: World, tp: T.Any) -> Store:  #178 (line in Coconut source)
    """The store behind a component's ReadOnly."""  #179 (line in Coconut source)
    store: T.Any = world.stores[tp]  #180 (line in Coconut source)
    if not (_coconut.isinstance)(store, ReadOnly):  #181 (line in Coconut source)
        raise TypeError(f"{_name(tp)} isn't read-only")  #182 (line in Coconut source)
    return store.inner  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_only)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def setReadOnly(ety: Entity, x: T.Any) -> System[Unit]:  #186 (line in Coconut source)
    """
    setReadOnly :: Entity -> c -> SystemT w m ()
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(acting)(  #190 (line in Coconut source)
        lambda world: _read_only(world, x.__component__).__explSet__(ety.unEntity, x))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setReadOnly)  #186 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def destroyReadOnly(tp: T.Any, ety: Entity) -> System[Unit]:  #195 (line in Coconut source)
    """
    destroyReadOnly :: Entity -> Proxy c -> SystemT w m ()
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(acting)(lambda world: _read_only(world, tp).__explDestroy__(ety.unEntity))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroyReadOnly)  #195 (line in Coconut source)


__all__ = [  #202 (line in Coconut source)
    "Map",  #203 (line in Coconut source)
    "Unique",  #204 (line in Coconut source)
    "Global",  #205 (line in Coconut source)
    "Cache",  #206 (line in Coconut source)
    "ReadOnly",  #207 (line in Coconut source)
    "setReadOnly",  #208 (line in Coconut source)
    "destroyReadOnly"]  #209 (line in Coconut source)
