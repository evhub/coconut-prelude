#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7449772

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Apecs/Experimental/Reactive.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Apecs.Experimental.Reactive: stores that also tell something else about each
change, such as an index that finds entities by their components.

    @component(Reactive$(EnumMap, Map))
    data Team(red: bool)

    withReactive(Team, enumLookup$(Team(True)))     the entities of the red team
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from collections import defaultdict  #12 (line in Coconut source)

from prelude.Apecs.Components import MaybeStore  #14 (line in Coconut source)
from prelude.Apecs.Core import Entity  #15 (line in Coconut source)
from prelude.Apecs.Core import Store  #15 (line in Coconut source)
from prelude.Apecs.Core import System  #15 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #16 (line in Coconut source)
from prelude.base.enum import fromEnum  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import putStrLn  #18 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.base.show import show  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #21 (line in Coconut source)


class Reacts():  #24 (line in Coconut source)
    """
    class Monad m => Reacts m r where
        rempty :: m r
        react :: Entity -> Maybe (Elem r) -> Maybe (Elem r) -> r -> m ()
    -- a subclass takes the type of component to make a new one, and defines
    --  __react__(ety, old, new), which is called before each change
    """  #31 (line in Coconut source)

    def __react__(self, ety: Entity, old: Maybe[T.Any], new: Maybe[T.Any]) -> None:  #33 (line in Coconut source)
        raise NotImplementedError(f"{type(self).__name__} doesn't define __react__")  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #34 (line in Coconut source)

class _Both(Reacts):  #37 (line in Coconut source)
    """instance (Reacts m a, Reacts m b) => Reacts m (a, b)"""  #38 (line in Coconut source)

    def __init__(self, parts: T.Tuple[Reacts, ...]) -> None:  #40 (line in Coconut source)
        self.parts = parts  #41 (line in Coconut source)


    def __react__(self, ety: Entity, old: Maybe[T.Any], new: Maybe[T.Any]) -> None:  #43 (line in Coconut source)
        consume((part.__react__(ety, old, new) for part in self.parts))  #44 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #44 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #44 (line in Coconut source)

class Reactive(Store):  #47 (line in Coconut source)
    """
    data Reactive r s = Reactive r s
    -- Reactive$(reacts, inner) is a store like inner's, whose changes are
    --  told to a Reacts, or each of a tuple of them
    """  #52 (line in Coconut source)

    def __init__(self, reacts: T.Any, inner: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> None:  #54 (line in Coconut source)
        self.reacts: T.Any = (  #55 (line in Coconut source)
            tuple((part(tp) for part in reacts)) if  #56 (line in Coconut source)
            (_is_plain_tuple)(reacts) else reacts(tp))  #57 (line in Coconut source)
        self.told: Reacts = (  #59 (line in Coconut source)
            _Both(self.reacts) if (_is_plain_tuple)(reacts) else self.reacts)  #60 (line in Coconut source)
        self.inner = inner(tp)  #62 (line in Coconut source)


    def shown(self) -> str:  #64 (line in Coconut source)
        return f"a Reactive {self.inner.shown()}"  #64 (line in Coconut source)


    def _tell(self, ety: int, new: Maybe[T.Any]) -> None:  #66 (line in Coconut source)
        self.told.__react__(Entity(ety), MaybeStore(self.inner).__explGet__(ety), new)  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __explGet__(self, ety: int) -> T.Any:  #69 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explGet__)(ety)  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __explExists__(self, ety: int) -> bool:  #71 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explExists__)(ety)  #71 (line in Coconut source)


    def __explSet__(self, ety: int, x: T.Any) -> None:  #73 (line in Coconut source)
        self._tell(ety, Just(x))  #74 (line in Coconut source)
        self.inner.__explSet__(ety, x)  #75 (line in Coconut source)


    def __explDestroy__(self, ety: int) -> None:  #77 (line in Coconut source)
        self._tell(ety, Nothing())  #78 (line in Coconut source)
        self.inner.__explDestroy__(ety)  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explMembers__)()  #81 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #81 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #81 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def withReactive(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> System[T.Any]:  #84 (line in Coconut source)
    """
    withReactive :: (Component (Elem r), Has w m (Elem r), Storage (Elem r) ~ Reactive r s)
        => (r -> m a) -> SystemT w m a
    -- func of what the type of component's store tells about changes
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda world: func(world.stores[tp].reacts))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withReactive)  #84 (line in Coconut source)


class Printer(Reacts):  #93 (line in Coconut source)
    """
    data Printer c = Printer
    -- prints each change
    """  #97 (line in Coconut source)

    def __init__(self, tp: T.Any) -> None:  #99 (line in Coconut source)
        self.component = tp  #100 (line in Coconut source)


    def __react__(self, ety: Entity, old: Maybe[T.Any], new: Maybe[T.Any]) -> None:  #102 (line in Coconut source)
        consume(  #103 (line in Coconut source)
            (unIO(putStrLn(f"Entity {ety.unEntity}: {what}"))  #104 (line in Coconut source)
            for what in _change(old, new)))  #105 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #103 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

if TYPE_CHECKING:  #109 (line in Coconut source)
    def _change(old: Maybe[T.Any], new: Maybe[T.Any]) -> T.List[str]:  #109 (line in Coconut source)
        """What Printer says about a change, if anything."""  #109 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #109 (line in Coconut source)
            if _coconut.isinstance(old, _coconut.unhandled_data_type(Just, 1)[0] or Just) and _coconut.isinstance(old, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #109 (line in Coconut source)
                pass  #109 (line in Coconut source)
            elif _coconut.isinstance(old, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #109 (line in Coconut source)
                _coconut.match_unhandled(old)  #109 (line in Coconut source)
                if _coconut.isinstance(new, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(new, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #109 (line in Coconut source)
                    pass  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut.match_must_be_total(new)  #109 (line in Coconut source)
            elif _coconut.isinstance(old, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #109 (line in Coconut source)
                _coconut.match_unhandled(old)  #109 (line in Coconut source)
                if _coconut.isinstance(new, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(new, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #109 (line in Coconut source)
                    pass  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut.match_must_be_total(new)  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut.match_must_be_total(old)  #109 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_item_0 = old  #112 (line in Coconut source)
        _coconut_case_item_1 = new  #112 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        if _coconut.bool():  #112 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #112 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #112 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #112 (line in Coconut source)
            return ["destroyed component " + show(_coconut_case_x_0),]  #112 (line in Coconut source)
        _coconut_case_item_2 = old  #113 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #113 (line in Coconut source)
        _coconut_case_item_3 = new  #113 (line in Coconut source)
        if _coconut.bool():  #113 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #113 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Just)  #113 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_3))[0]  #113 (line in Coconut source)
            return ["created component " + show(_coconut_case_x_1),]  #113 (line in Coconut source)
        _coconut_case_item_4 = old  #114 (line in Coconut source)
        _coconut_case_item_5 = new  #114 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #114 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Just)  #114 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_4))[0]  #114 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_5))[0]  #114 (line in Coconut source)
            return [f"update component {show(_coconut_case_x_2)} to {show(y)}",]  #114 (line in Coconut source)
        _coconut_case_item_6 = old  #115 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        _coconut_case_item_7 = new  #115 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        if _coconut.bool():  #115 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_2)  #115 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_3)  #115 (line in Coconut source)
            return []  #115 (line in Coconut source)


        raise _coconut.NotImplementedError  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_match_params('2 old, new', {"old": 'Maybe[T.Any]', "new": 'Maybe[T.Any]', "return": 'T.List[str]'})  #109 (line in Coconut source)
    def _change(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """What Printer says about a change, if anything."""  #109 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_match_temp_2 = _coconut_match_temp_3 = _coconut_sentinel  #109 (line in Coconut source)
        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if not TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #112 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #112 (line in Coconut source)
                if _coconut_match_args_len == 2:  #112 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #112 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #112 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #112 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_3 is not None):  #112 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_0 = True  #112 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #112 (line in Coconut source)
                            _coconut_match_check_0 = None  #112 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #112 (line in Coconut source)
                if _coconut_match_check_0:  #112 (line in Coconut source)
                    x = _coconut_match_set_name_x  #112 (line in Coconut source)

                    return ["destroyed component " + show(x),]  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if not TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) if _coconut_match_args_len == 2 else False  #113 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #113 (line in Coconut source)
                if _coconut_match_args_len == 2:  #113 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #113 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #113 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))) and (_coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #113 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_1 is not None):  #113 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_0 = True  #113 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #113 (line in Coconut source)
                            _coconut_match_check_0 = None  #113 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    x = _coconut_match_set_name_x  #113 (line in Coconut source)

                    return ["created component " + show(x),]  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #114 (line in Coconut source)
                if _coconut_match_args_len == 2:  #114 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #114 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #114 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and ((not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_9 or _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #114 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #114 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #114 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #114 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #114 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_11[0]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_0 = True  #114 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #114 (line in Coconut source)
                            _coconut_match_check_0 = None  #114 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    x = _coconut_match_set_name_x  #114 (line in Coconut source)
                    y = _coconut_match_set_name_y  #114 (line in Coconut source)

                    return [f"update component {show(x)} to {show(y)}",]  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #115 (line in Coconut source)
                if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #115 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))) and ((not TYPE_CHECKING and _coconut_match_temp_3 is _coconut_match_temp_13 or _coconut.isinstance(_coconut_match_temp_13, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))):  #115 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #115 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #115 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_0 = True  #115 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #115 (line in Coconut source)
                            _coconut_match_check_0 = None  #115 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, Nothing, 'Nothing', 0, ())  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)

                    return []  #115 (line in Coconut source)



        if not _coconut_match_check_0:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _change', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #109 (line in Coconut source)




class _Index(Reacts):  #118 (line in Coconut source)
    """The entities that have each component, by a key that can be hashed."""  #119 (line in Coconut source)

    def __init__(self, tp: T.Any) -> None:  #121 (line in Coconut source)
        self.entities: T.DefaultDict[T.Any, T.Set[Entity]] = defaultdict(set)  #122 (line in Coconut source)


    def key(self, x: T.Any) -> T.Any:  #124 (line in Coconut source)
        return x  #124 (line in Coconut source)


    def __react__(self, ety: Entity, old: Maybe[T.Any], new: Maybe[T.Any]) -> None:  #126 (line in Coconut source)
        consume((self.entities[self.key(x)].discard(ety) for x in old.__toList__()))  #127 (line in Coconut source)
        consume((self.entities[self.key(x)].add(ety) for x in new.__toList__()))  #128 (line in Coconut source)


    def lookup(self, x: T.Any) -> T.List[Entity]:  #130 (line in Coconut source)
        return sorted(self.entities.get(self.key(x), ()), key=((lambda _coconut_obj: _coconut_obj.unEntity) if TYPE_CHECKING else _coconut.operator.attrgetter("unEntity")))  #131 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #131 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #131 (line in Coconut source)

class EnumMap(_Index):  #134 (line in Coconut source)
    """
    newtype EnumMap c = EnumMap (IORef (IntMap IntSet))
    -- finds entities by their component, which has an Enum instance
    """  #138 (line in Coconut source)

    @_coconut_tco  #140 (line in Coconut source)
    def key(self, x: T.Any) -> int:  #140 (line in Coconut source)
        return _coconut_tail_call_of(fromEnum)(x)  #140 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #140 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #140 (line in Coconut source)

class OrdMap(_Index):  #143 (line in Coconut source)
    """
    newtype OrdMap c = OrdMap (IORef (Map c IntSet))
    -- finds entities by their component, which here can be anything that has
    --  a hash
    """  #148 (line in Coconut source)


class IxMap(_Index):  #151 (line in Coconut source)
    """
    newtype IxMap c = IxMap (IOArray c IntSet)
    -- the same as OrdMap, which is as fast as an array here
    """  #155 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def enumLookup(x: T.Any, index: EnumMap) -> IO[T.List[Entity]]:  #158 (line in Coconut source)
    """
    enumLookup :: (MonadIO m, Enum c) => c -> EnumMap c -> m [Entity]
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: index.lookup(x))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumLookup)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def ordLookup(x: T.Any, index: OrdMap) -> IO[T.List[Entity]]:  #165 (line in Coconut source)
    """
    ordLookup :: (MonadIO m, Ord c) => c -> OrdMap c -> m [Entity]
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: index.lookup(x))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordLookup)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def ixLookup(x: T.Any, index: IxMap) -> IO[T.List[Entity]]:  #172 (line in Coconut source)
    """
    ixLookup :: (MonadIO m, Ix c) => c -> IxMap c -> m [Entity]
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: index.lookup(x))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ixLookup)  #172 (line in Coconut source)


class ComponentCount(_coconut.NamedTuple("ComponentCount", [("componentCountCurrent", 'int'), ("componentCountMax", 'int')])):  #179 (line in Coconut source)
    """
    data ComponentCount c = ComponentCount
        { componentCountCurrent :: Int, componentCountMax :: Int }
    -- how many entities have a component, and the most that ever had one at
    --  the same time
    """  #185 (line in Coconut source)


    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('componentCountCurrent', 'componentCountMax')  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        componentCountCurrent: int  #179 (line in Coconut source)
        componentCountMax: int  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (componentCountCurrent, componentCountMax,) = _coconut.data_field_getters(2)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
    def __new__(cls, componentCountCurrent: int=0, componentCountMax: int=0):  #179 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (componentCountCurrent, componentCountMax))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #179 (line in Coconut source)
        _field_defaults = {"componentCountCurrent": __new__.__defaults__[0], "componentCountMax": __new__.__defaults__[1]}  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('componentCountCurrent', 'componentCountMax'))  #179 (line in Coconut source)

class ComponentCounter(Reacts):  #188 (line in Coconut source)
    """
    newtype ComponentCounter c = ComponentCounter (IORef (ComponentCount c))
    """  #191 (line in Coconut source)

    def __init__(self, tp: T.Any) -> None:  #193 (line in Coconut source)
        self.count = ComponentCount()  #194 (line in Coconut source)


    def __react__(self, ety: Entity, old: Maybe[T.Any], new: Maybe[T.Any]) -> None:  #196 (line in Coconut source)
        now = (  #197 (line in Coconut source)
            self.count.componentCountCurrent  #198 (line in Coconut source)
            + len([*new.__toList__(),])  #199 (line in Coconut source)
            - len([*old.__toList__(),]))  #200 (line in Coconut source)
        self.count = ComponentCount(now, max(now, self.count.componentCountMax))  # NOQA (it's what changes)  #202 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (it's what changes)  #202 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (it's what changes)  #202 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def readComponentCount(counter: ComponentCounter) -> IO[ComponentCount]:  #205 (line in Coconut source)
    """
    readComponentCount :: MonadIO m => ComponentCounter c -> m (ComponentCount c)
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: counter.count)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readComponentCount)  #205 (line in Coconut source)


__all__ = [  #212 (line in Coconut source)
    "Reacts",  #213 (line in Coconut source)
    "Reactive",  #214 (line in Coconut source)
    "withReactive",  #215 (line in Coconut source)
    "Printer",  #216 (line in Coconut source)
    "EnumMap",  #217 (line in Coconut source)
    "enumLookup",  #218 (line in Coconut source)
    "OrdMap",  #219 (line in Coconut source)
    "ordLookup",  #220 (line in Coconut source)
    "IxMap",  #221 (line in Coconut source)
    "ixLookup",  #222 (line in Coconut source)
    "ComponentCounter",  #223 (line in Coconut source)
    "readComponentCount",  #224 (line in Coconut source)
    "ComponentCount"]  #225 (line in Coconut source)
