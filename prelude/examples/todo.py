#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa1bd8b36

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/examples/todo.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A to-do list: a web service whose server, client, and links all come from one
description of its API (Servant), with a command line for both ends of it.

    python -m prelude.examples.todo serve 3000
    python -m prelude.examples.todo add "Write a server" 3000
    python -m prelude.examples.todo done 1 3000
    python -m prelude.examples.todo list 3000
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



from prelude import *  # NOQA (everything in the Prelude)  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultManagerSettings  #22 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #22 (line in Coconut source)
from prelude.Network.Wai import Application  #23 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import run  #24 (line in Coconut source)
from prelude.Servant import JSON  #25 (line in Coconut source)
from prelude.Servant import Capture  #25 (line in Coconut source)
from prelude.Servant import DeleteNoContent  #25 (line in Coconut source)
from prelude.Servant import Get  #25 (line in Coconut source)
from prelude.Servant import Handler  #25 (line in Coconut source)
from prelude.Servant import Headers  #25 (line in Coconut source)
from prelude.Servant import NoContent  #25 (line in Coconut source)
from prelude.Servant import PostCreated  #25 (line in Coconut source)
from prelude.Servant import QueryFlag  #25 (line in Coconut source)
from prelude.Servant import ReqBody  #25 (line in Coconut source)
from prelude.Servant import Header  #25 (line in Coconut source)
from prelude.Servant import WithHeaders  #25 (line in Coconut source)
from prelude.Servant import addHeader  #25 (line in Coconut source)
from prelude.Servant import err404  #25 (line in Coconut source)
from prelude.Servant import safeLink  #25 (line in Coconut source)
from prelude.Servant import serve  #25 (line in Coconut source)
from prelude.Servant import throwError  #25 (line in Coconut source)
from prelude.Servant.Client import BaseUrl  #44 (line in Coconut source)
from prelude.Servant.Client import ClientM  #44 (line in Coconut source)
from prelude.Servant.Client import Http  #44 (line in Coconut source)
from prelude.Servant.Client import client  #44 (line in Coconut source)
from prelude.Servant.Client import mkClientEnv  #44 (line in Coconut source)
from prelude.Servant.Client import runClientM  #44 (line in Coconut source)
from prelude.System.Environment import getArgs  #52 (line in Coconut source)
from prelude.Web.HttpApiData import toUrlPiece  #53 (line in Coconut source)


class Item(_coconut.typing.NamedTuple("Item", [("id", 'int'), ("what", 'str'), ("done", 'bool')])):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('id', 'what', 'done')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        id: int  #56 (line in Coconut source)
        what: str  #56 (line in Coconut source)
        done: bool  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id, what, done,) = _coconut.data_field_getters(3)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    def __new__(cls, id: int, what: str, done: bool=False):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (id, what, done))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #56 (line in Coconut source)
        _field_defaults = {"done": __new__.__defaults__[0]}  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id', 'what', 'done'))  #56 (line in Coconut source)


if TYPE_CHECKING:  #59 (line in Coconut source)
    Items = _coconut.TypeAliasType("Items", '_coconut.typing.Sequence[Item]')  # type: _coconut.typing.TypeAlias  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    Items = _coconut_type_alias('Items', '_coconut.typing.Sequence[Item]', _coconut.globals())  #59 (line in Coconut source)


#: GET /items lists what's left to do, and with ?all, what's done as well
listItems = "items" / QueryFlag("all") / Get([JSON,], Items)  #62 (line in Coconut source)
#: POST /items adds something, and says where it is
addItem = (  #64 (line in Coconut source)
    "items"  #65 (line in Coconut source)
    / ReqBody([JSON,], str)  #66 (line in Coconut source)
    / PostCreated([JSON,], WithHeaders([Header("Location", str),], Item)))  #67 (line in Coconut source)
getItem = "items" / Capture("id", int) / Get([JSON,], Item)  #69 (line in Coconut source)
#: DELETE /items/3 marks it as done
finishItem = "items" / Capture("id", int) / DeleteNoContent  #71 (line in Coconut source)

api = listItems | addItem | getItem | finishItem  #73 (line in Coconut source)


# The server, whose handlers have to have the types that the API gives them:


if TYPE_CHECKING:  #79 (line in Coconut source)
    Store = _coconut.TypeAliasType("Store", 'TVar[frozendict[int, Item]]')  # type: _coconut.typing.TypeAlias  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    Store = _coconut_type_alias('Store', 'TVar[frozendict[int, Item]]', _coconut.globals())  #79 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def change(store: Store, func: _coconut.typing.Callable[[frozendict[int, Item]], (_coconut.typing.Tuple[_coconut_typevar_A_0, frozendict[int, Item]])]) -> STM[_coconut_typevar_A_0]:  #82 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            items = _coconut.typing.cast(_coconut.typing.Any, None)  #83 (line in Coconut source)
        else:  #83 (line in Coconut source)
            try: items = _coconut_lambda_locals_0['items'] if 'items' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #83 (line in Coconut source)
            except _coconut.NameError: pass  #83 (line in Coconut source)
        @_coconut_tco  #83 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #83 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
            _coconut_match_check_0 = False  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #83 (line in Coconut source)
                result = _coconut_sentinel  #83 (line in Coconut source)
                after = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #83 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #83 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_0[0]  #83 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_0[1]  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                result = _coconut_match_set_name_result  #83 (line in Coconut source)
                after = _coconut_match_set_name_after  #83 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #83 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((result, after)) => writeTVar(store, after) `seqM` STM.__pure__(result))(func(items))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)
            if _coconut_match_check_0 is False:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((result, after)) => writeTVar(store, after) `seqM` STM.__pure__(result))(func(items))', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(writeTVar(store, after), STM.__pure__(result))  #84 (line in Coconut source)

        return _coconut_lambda_0  #83 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(store), (lambda items: ((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: items, ))  #83 (line in Coconut source)
        ))(func(items)))))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(change)  #82 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def app(store: Store) -> Application:  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def _coconut_where_every_0(finished: bool) -> Handler[Items]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(liftIO(readTVarIO(store)).__fmap__)(  #91 (line in Coconut source)
            lambda items: [item for item in items.values() if finished or not item.done])  #92 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_every_0, None, lambda: {"bool": lambda: bool, "Handler": lambda: Handler, "Items": lambda: Items})  #90 (line in Coconut source)


    def _coconut_where__with_0(items: frozendict[int, Item], what: str) -> (_coconut.typing.Tuple[Item, frozendict[int, Item]]):  #95 (line in Coconut source)
        _coconut_where_new_0 = Item(len(items) + 1, what)  #97 (line in Coconut source)

        return (_coconut_where_new_0, items | {_coconut_where_new_0.id: _coconut_where_new_0})  #96 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__with_0, None, lambda: {"frozendict": lambda: frozendict, "int": lambda: int, "Item": lambda: Item, "str": lambda: str, "_coconut": lambda: _coconut})  #95 (line in Coconut source)


    @do  #99 (line in Coconut source)
    async def _coconut_where_add_0(what: str) -> Handler[Headers[Item]]:  #100 (line in Coconut source)
        new = await liftIO(atomically(change(store, _coconut_complex_partial(_coconut_where__with_0, {1: what}, 2, ()))))  #101 (line in Coconut source)
        return return_(  #102 (line in Coconut source)
            addHeader("/" + toUrlPiece(safeLink(api, getItem)(new.id)), new))  #103 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_add_0, None, lambda: {"str": lambda: str, "Handler": lambda: Handler, "Headers": lambda: Headers, "Item": lambda: Item})  #99 (line in Coconut source)


    @do  #106 (line in Coconut source)
    async def _coconut_where_one_0(uid: int) -> Handler[Item]:  #107 (line in Coconut source)
        items = await liftIO(readTVarIO(store))  #108 (line in Coconut source)
        return return_(items[uid]) if uid in items else throwError(err404)  #109 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_one_0, None, lambda: {"int": lambda: int, "Handler": lambda: Handler, "Item": lambda: Item})  #106 (line in Coconut source)


    @do  #111 (line in Coconut source)
    async def _coconut_where_finish_0(uid: int) -> Handler[NoContent]:  #112 (line in Coconut source)
        item = await _coconut_where_one_0(uid)  #113 (line in Coconut source)
        await liftIO(  #114 (line in Coconut source)
            atomically(  #115 (line in Coconut source)
                change(store, lambda items: ((), items | {uid: item._replace(done=True)}))))  #116 (line in Coconut source)
        return return_(NoContent())  #119 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_finish_0, None, lambda: {"int": lambda: int, "Handler": lambda: Handler, "NoContent": lambda: NoContent})  #111 (line in Coconut source)


    return _coconut_tail_call_of(serve)(api, (_coconut_where_every_0, _coconut_where_add_0, _coconut_where_one_0, _coconut_where_finish_0))  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #88 (line in Coconut source)


newStore: IO[Store] = newTVarIO(frozendict())  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


# The client, whose functions come from the API too:


askItems, askAdd, _, askFinish = client(api)  #128 (line in Coconut source)


def shown(item: Item) -> str:  #131 (line in Coconut source)
    return f"{item.id}. [{'x' if item.done else ' '}] {item.what}"  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #131 (line in Coconut source)


usage = "Usage: todo (serve | list [all] | add WHAT | done NUMBER) PORT"  #134 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def command(args: _coconut.typing.Sequence[str]) -> ClientM[str]:  #137 (line in Coconut source)
        """What a command does to a service that's running, and what there is to say about it."""  #137 (line in Coconut source)

        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #140 (line in Coconut source)
            _coconut_case_item_0 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
            assert _coconut_case_item_0 == "list"  #140 (line in Coconut source)
            return askItems(False).__fmap__(_coconut_base_compose(_coconut_builtin_partial(map, shown), ("\n".join, 0, False)))  #140 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 2 and _coconut.bool():  #141 (line in Coconut source)
            _coconut_case_item_1 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #141 (line in Coconut source)
            assert _coconut_case_item_1 == "list"  #141 (line in Coconut source)
            _coconut_case_item_2 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #141 (line in Coconut source)
            assert _coconut_case_item_2 == "all"  #141 (line in Coconut source)
            return askItems(True).__fmap__(_coconut_base_compose(_coconut_builtin_partial(map, shown), ("\n".join, 0, False)))  #141 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 2 and _coconut.bool():  #142 (line in Coconut source)
            _coconut_case_item_3 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
            assert _coconut_case_item_3 == "add"  #142 (line in Coconut source)
            what = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
            return askAdd(what).__fmap__(lambda added: shown(added.getResponse))  #142 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 2 and _coconut.bool():  #143 (line in Coconut source)
            _coconut_case_item_4 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #143 (line in Coconut source)
            assert _coconut_case_item_4 == "done"  #143 (line in Coconut source)
            number = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #143 (line in Coconut source)
            return askFinish(int(number)).__fmap__(const("Done"))  #143 (line in Coconut source)
        return return_(usage)  #144 (line in Coconut source)


else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": '_coconut.typing.Sequence[str]', "return": 'ClientM[str]'})  #138 (line in Coconut source)
    def command(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """What a command does to a service that's running, and what there is to say about it."""  #137 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
        if not _coconut_match_check_1:  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #140 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 1) and (_coconut_match_temp_1[0] == "list"):  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #140 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def command:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)

                return _coconut_tail_call_of(askItems(False).__fmap__)(_coconut_base_compose(_coconut_builtin_partial(map, shown), ("\n".join, 0, False)))  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #141 (line in Coconut source)
            if not TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 1 else -1  #141 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #141 (line in Coconut source)
                if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #141 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2) and (_coconut_match_temp_2[0] == "list") and (_coconut_match_temp_2[1] == "all"):  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_1 = True  #141 (line in Coconut source)
                if _coconut_match_check_1:  #141 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #141 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def command:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)

                    return _coconut_tail_call_of(askItems(True).__fmap__)(_coconut_base_compose(_coconut_builtin_partial(map, shown), ("\n".join, 0, False)))  #141 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #142 (line in Coconut source)
                if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #142 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2) and (_coconut_match_temp_3[0] == "add"):  #142 (line in Coconut source)
                        _coconut_match_set_name_what = _coconut_match_temp_3[1]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_1 = True  #142 (line in Coconut source)
                if _coconut_match_check_1:  #142 (line in Coconut source)
                    what = _coconut_match_set_name_what  #142 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #142 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def command:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #142 (line in Coconut source)

                    return _coconut_tail_call_of(askAdd(what).__fmap__)(lambda added: shown(added.getResponse))  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #143 (line in Coconut source)
                if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #143 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut_match_temp_4[0] == "done"):  #143 (line in Coconut source)
                        _coconut_match_set_name_number = _coconut_match_temp_4[1]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_1 = True  #143 (line in Coconut source)
                if _coconut_match_check_1:  #143 (line in Coconut source)
                    number = _coconut_match_set_name_number  #143 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #143 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def command:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #143 (line in Coconut source)

                    return _coconut_tail_call_of(askFinish(int(number)).__fmap__)(const("Done"))  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)

                return _coconut_tail_call_of(return_)(usage)  #144 (line in Coconut source)



        if _coconut_match_check_1 is False:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def command:', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)




@do  #147 (line in Coconut source)
async def ask(args: _coconut.typing.Sequence[str], port: int) -> IO[str]:  #148 (line in Coconut source)
    manager = await newManager(defaultManagerSettings)  #149 (line in Coconut source)
    result = await runClientM(  #150 (line in Coconut source)
        command(args), mkClientEnv(manager, BaseUrl(Http(), "localhost", port)))  #151 (line in Coconut source)
    return return_(either(lambda err: f"That didn't work: {err}", ident, result))  #153 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #147 (line in Coconut source)


@do  #156 (line in Coconut source)
async def main() -> IO[Unit]:  #157 (line in Coconut source)
    _coconut_case_match_to_0 = await getArgs  #158 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #159 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #159 (line in Coconut source)
        _coconut_match_set_name_port = _coconut_sentinel  #159 (line in Coconut source)
        port = _coconut_sentinel  #159 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "serve"):  #159 (line in Coconut source)
        _coconut_match_set_name_port = _coconut_case_match_to_0[1]  #159 (line in Coconut source)
        _coconut_case_match_check_0 = True  #159 (line in Coconut source)
    if _coconut_case_match_check_0:  #159 (line in Coconut source)
        port = _coconut_match_set_name_port  #159 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #159 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["serve", port]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #159 (line in Coconut source)
        store = await newStore  #160 (line in Coconut source)
        return run(int(port), app(store))  #161 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
            _coconut_match_set_name_port = _coconut_sentinel  #162 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #162 (line in Coconut source)
            port = _coconut_sentinel  #162 (line in Coconut source)
            args = _coconut_sentinel  #162 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #162 (line in Coconut source)
            _coconut_match_temp_5 = _coconut.list(_coconut_case_match_to_0)  #162 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_5) >= 1:  #162 (line in Coconut source)
                _coconut_match_set_name_port = _coconut_match_temp_5[-1]  #162 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_temp_5[:-1]  #162 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_6  #162 (line in Coconut source)
                _coconut_case_match_check_0 = True  #162 (line in Coconut source)
        if _coconut_case_match_check_0:  #162 (line in Coconut source)
            port = _coconut_match_set_name_port  #162 (line in Coconut source)
            args = _coconut_match_set_name_args  #162 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #162 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [*args, port]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #162 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
            answer = await ask(args, int(port))  #163 (line in Coconut source)
            return putStrLn(answer)  #164 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #165 (line in Coconut source)
        return putStrLn(usage)  #166 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(main)  #156 (line in Coconut source)


if __name__ == "__main__":  #169 (line in Coconut source)
    unIO(main())  #170 (line in Coconut source)
