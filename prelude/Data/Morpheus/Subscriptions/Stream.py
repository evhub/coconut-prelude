#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6513114c

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Subscriptions/Stream.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Subscriptions.Stream: answering requests, whose events are for
others, and the messages of a WebSocket.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.foldable import mapM  #9 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Data.Morpheus.App import App  #11 (line in Coconut source)
from prelude.Data.Morpheus.App import runAppStream  #11 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import Publish  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import ResponseEvent  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import Subscribe  #12 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import asError  #13 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import Data  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import Errors  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import GQLRequest  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #15 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import resultOr  #15 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import ApolloAction  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import ConnectionInit  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlConnectionAck  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlError  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlPong  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import Ping  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import SessionStart  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import SessionStop  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import apolloFormat  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import toApolloResponse  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import SessionID  #28 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import Updates  #28 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import endSession  #28 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import insertConnection  #28 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import startSession  #28 (line in Coconut source)
from prelude.Data.UUID import UUID  #31 (line in Coconut source)


class SubContext(_coconut.NamedTuple("SubContext", [("listener", 'T.Any'), ("callback", '_coconut.typing.Callable[[bytes], T.Any]'), ("updateStore", '_coconut.typing.Callable[[Updates], T.Any]')])):  #34 (line in Coconut source)
    """
    data ApiContext SUB event m = SubContext
      { listener :: m ByteString
      , callback :: ByteString -> m ()
      , updateStore :: (ClientConnectionStore event m -> ClientConnectionStore event m) -> m () }
    -- how to get a message from a client and send it one, and where it's noted
    --  what it's subscribed to
    """  #46 (line in Coconut source)


    # What a message does, which is an update to what's stored, or an answer:


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('listener', 'callback', 'updateStore')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        listener: T.Any  #34 (line in Coconut source)
        callback: _coconut.typing.Callable[[bytes], T.Any]  #34 (line in Coconut source)
        updateStore: _coconut.typing.Callable[[Updates], T.Any]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (listener, callback, updateStore,) = _coconut.data_field_getters(3)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('listener', 'callback', 'updateStore'))  #34 (line in Coconut source)

class _coconut_union__Output(_coconut.union_base):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Update], _coconut.typing.Type[_Message]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Output]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('_Update', '_Message')  #52 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Output = _coconut.class_named(_coconut_py_str('_Output'))(_coconut_union__Output)  #52 (line in Coconut source)
class _Update(_coconut_union__Output, _coconut.NamedTuple("_Update", [("func", 'Updates')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('func',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        func: Updates  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #53 (line in Coconut source)
class _Message(_coconut_union__Output, _coconut.NamedTuple("_Message", [("text", 'bytes')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('text',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        text: bytes  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #54 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    _Output: _coconut.typing.TypeAlias = _Update | _Message  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union__Output.__union_variants__ = (_Update, _Message)  #52 (line in Coconut source)
    _coconut_union__Output.__union__ = _coconut_union__Output  #52 (line in Coconut source)
    _Output = _coconut_union__Output  #52 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    _Outputs = _coconut.TypeAliasType("_Outputs", 'Either[bytes, _coconut.typing.Sequence[_Output]]')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _Outputs = _coconut_type_alias('_Outputs', 'Either[bytes, _coconut.typing.Sequence[_Output]]', _coconut.globals())  #57 (line in Coconut source)



@_coconut_tco  #60 (line in Coconut source)
def runStreamWS(scope: SubContext, app: App, client: UUID) -> T.Any:  #60 (line in Coconut source)
    """
    runStreamWS :: Monad m => ApiContext SUB e m -> App e m -> UUID -> m ()
    -- waits for one message from a client, and does what it says
    """  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def _coconut_lambda_0(message: bytes):  #66 (line in Coconut source)
        return _coconut_tail_call_of((bind))(T.cast(  #66 (line in Coconut source)
                T.Any, _outputs(app, client, message)),  #67 (line in Coconut source)
            _coconut_partial(_done, scope, client))  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #65 (line in Coconut source)
        lambda: {"bytes": lambda: bytes})  #66 (line in Coconut source)



    return _coconut_tail_call_of((bind))(T.cast(T.Any, scope.listener), (_coconut_lambda_0))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStreamWS)  #60 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def _done(scope: SubContext, client: UUID, outputs: _Outputs) -> T.Any:  #72 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #72 (line in Coconut source)
            if _coconut.isinstance(outputs, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(outputs, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #72 (line in Coconut source)
                pass  #72 (line in Coconut source)
            else:  #72 (line in Coconut source)
                _coconut.match_must_be_total(outputs)  #72 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut.isinstance(outputs, Left):  #74 (line in Coconut source)
            problem = _coconut.data_fields_tuple(_coconut.fields_of(Left)(outputs))[0]  #74 (line in Coconut source)
            return scope.callback(problem)  #74 (line in Coconut source)
        if _coconut.isinstance(outputs, Right):  #75 (line in Coconut source)
            _coconut_case_outputs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(outputs))[0]  #75 (line in Coconut source)
            return mapM_(  #75 (line in Coconut source)
                _coconut_partial(_output, scope),  #76 (line in Coconut source)
                [_Update(_coconut_partial(insertConnection, client, scope.callback)), *_coconut_case_outputs_0])  #77 (line in Coconut source)


        raise _coconut.NotImplementedError  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('3 scope, client, outputs', {"scope": 'SubContext', "client": 'UUID', "outputs": '_Outputs', "return": 'T.Any'})  #72 (line in Coconut source)
    def _done(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("scope" not in _coconut_match_kwargs):  #74 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #74 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_1[0]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #74 (line in Coconut source)
                        _coconut_match_check_0 = None  #74 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #74 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #74 (line in Coconut source)

                return _coconut_tail_call_of(scope.callback)(problem)  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("scope" not in _coconut_match_kwargs) and ("client" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_set_name_client = _coconut_match_args[1]  #75 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #75 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_outputs = _coconut_match_temp_3[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #75 (line in Coconut source)
                        _coconut_match_check_0 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #75 (line in Coconut source)
                client = _coconut_match_set_name_client  #75 (line in Coconut source)
                outputs = _coconut_match_set_name_outputs  #75 (line in Coconut source)

                return _coconut_tail_call_of(mapM_)(_coconut_partial(  #75 (line in Coconut source)
                    _output, scope),  #76 (line in Coconut source)
                    [_Update(_coconut_partial(insertConnection, client, scope.callback)), *outputs])  #77 (line in Coconut source)



        if not _coconut_match_check_0:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _done', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #72 (line in Coconut source)




if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _output(scope: SubContext, output: _Output) -> T.Any:  #81 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #81 (line in Coconut source)
            if _coconut.isinstance(output, _Update) or _coconut.isinstance(output, _Message):  #81 (line in Coconut source)
                pass  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(output)  #81 (line in Coconut source)
        if _coconut.isinstance(output, _Update):  #83 (line in Coconut source)
            func = output.func  #83 (line in Coconut source)
            return scope.updateStore(func)  #83 (line in Coconut source)
        if _coconut.isinstance(output, _Message):  #84 (line in Coconut source)
            text = output.text  #84 (line in Coconut source)
            return scope.callback(text)  #84 (line in Coconut source)


        raise _coconut.NotImplementedError  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('2 scope, output', {"scope": 'SubContext', "output": '_Output', "return": 'T.Any'})  #81 (line in Coconut source)
    def _output(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Update):  #83 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Update and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, _Update, '_Update', 1)  #83 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #83 (line in Coconut source)
                func = _coconut_match_set_name_func  #83 (line in Coconut source)

                return _coconut_tail_call_of(scope.updateStore)(func)  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Message):  #84 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Message and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, _Message, '_Message', 1)  #84 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_7[0]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #84 (line in Coconut source)
                text = _coconut_match_set_name_text  #84 (line in Coconut source)

                return _coconut_tail_call_of(scope.callback)(text)  #84 (line in Coconut source)



        if _coconut_match_check_1 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _output', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




@_coconut_tco  #87 (line in Coconut source)
def _outputs(app: App, client: UUID, message: bytes) -> T.Any:  #87 (line in Coconut source)
    _coconut_case_match_to_0 = apolloFormat(message)  #88 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #89 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut.unmatched  #89 (line in Coconut source)
        problem = _coconut.unmatched  #89 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #89 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #89 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_8[0]  #89 (line in Coconut source)
            _coconut_case_match_check_0 = True  #89 (line in Coconut source)
    if _coconut_case_match_check_0:  #89 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #89 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Left(problem))  #89 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #90 (line in Coconut source)
        if TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #90 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #90 (line in Coconut source)
            action = _coconut.unmatched  #90 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #90 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #90 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_9[0]  #90 (line in Coconut source)
                _coconut_case_match_check_0 = True  #90 (line in Coconut source)
        if _coconut_case_match_check_0:  #90 (line in Coconut source)
            action = _coconut_match_set_name_action  #90 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #90 (line in Coconut source)
            return _coconut_tail_call_of(_of_action)(app, client, action)  #90 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #88 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #88 (line in Coconut source)
                _coconut.match_already_handled()  #88 (line in Coconut source)
            else:  #88 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #88 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #88 (line in Coconut source)

    raise _coconut_MatchError('match apolloFormat(message):', _coconut_case_match_to_0)  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outputs)  #87 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def _of_action(app: App, client: UUID, action: ApolloAction) -> T.Any:  #93 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #93 (line in Coconut source)
            if _coconut.isinstance(action, _coconut.unhandled_data_type(ConnectionInit, 0)[0] or ConnectionInit) or _coconut.isinstance(action, _coconut.unhandled_data_type(Ping, 0)[0] or Ping) or _coconut.isinstance(action, _coconut.unhandled_data_type(SessionStop, 1)[0] or SessionStop) or _coconut.isinstance(action, _coconut.unhandled_data_type(SessionStart, 2)[0] or SessionStart):  #93 (line in Coconut source)
                pass  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                _coconut.match_must_be_total(action)  #93 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ConnectionInit, 'ConnectionInit', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Ping, 'Ping', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SessionStop, 'SessionStop', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, SessionStart, 'SessionStart', 2)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ConnectionInit, _coconut.typing.cast(ConnectionInit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #95 (line in Coconut source)
        if _coconut.is_instance(action, _coconut_case_instance_0):  #95 (line in Coconut source)
            return pure(Right([_Message(toApolloResponse(GqlConnectionAck())),]))  #96 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Ping, _coconut.typing.cast(Ping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #97 (line in Coconut source)
        if _coconut.is_instance(action, _coconut_case_instance_1):  #97 (line in Coconut source)
            return pure(Right([_Message(toApolloResponse(GqlPong())),]))  #97 (line in Coconut source)
        if _coconut.isinstance(action, SessionStop):  #98 (line in Coconut source)
            _coconut_case_session_0 = _coconut.data_fields_tuple(_coconut.fields_of(SessionStop)(action))[0]  #98 (line in Coconut source)
            return pure(Right([_Update(_coconut_partial(endSession, SessionID(client, _coconut_case_session_0))),]))  #99 (line in Coconut source)
        if _coconut.isinstance(action, SessionStart):  #100 (line in Coconut source)
            _coconut_case_session_1 = _coconut.data_fields_tuple(_coconut.fields_of(SessionStart)(action))[0]  #100 (line in Coconut source)
            request = _coconut.data_fields_tuple(_coconut.fields_of(SessionStart)(action))[1]  #100 (line in Coconut source)
            return fmap(_coconut_partial(_started, SessionID(client, _coconut_case_session_1)), runAppStream(app, request))  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('3 app, client, action', {"app": 'App', "client": 'UUID', "action": 'ApolloAction', "return": 'T.Any'})  #93 (line in Coconut source)
    def _of_action(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_2:  #95 (line in Coconut source)
            if _coconut_match_args_len == 3:  #95 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ConnectionInit if TYPE_CHECKING or _coconut_type(ConnectionInit) is _coconut_type else _coconut_checkable(ConnectionInit)):  #95 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ConnectionInit, 'ConnectionInit', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_2 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #95 (line in Coconut source)
                        _coconut_match_check_2 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, ConnectionInit, 'ConnectionInit', 0, ())  #95 (line in Coconut source)
            if _coconut_match_check_2:  #95 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right([_Message(toApolloResponse(GqlConnectionAck())),]))  #96 (line in Coconut source)

        if not _coconut_match_check_2:  #97 (line in Coconut source)
            if _coconut_match_args_len == 3:  #97 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Ping if TYPE_CHECKING or _coconut_type(Ping) is _coconut_type else _coconut_checkable(Ping)):  #97 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Ping, 'Ping', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_2 = True  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #97 (line in Coconut source)
                        _coconut_match_check_2 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, Ping, 'Ping', 0, ())  #97 (line in Coconut source)
            if _coconut_match_check_2:  #97 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right([_Message(toApolloResponse(GqlPong())),]))  #97 (line in Coconut source)

        if not _coconut_match_check_2:  #98 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("client" not in _coconut_match_kwargs):  #98 (line in Coconut source)
                _coconut_match_set_name_client = _coconut_match_args[1]  #98 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, SessionStop if TYPE_CHECKING or _coconut_type(SessionStop) is _coconut_type else _coconut_checkable(SessionStop)):  #98 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, SessionStop, 'SessionStop', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_session = _coconut_match_temp_15[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_2 = True  #98 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #98 (line in Coconut source)
                        _coconut_match_check_2 = None  #98 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, SessionStop, 'SessionStop', 1, ())  #98 (line in Coconut source)
            if _coconut_match_check_2:  #98 (line in Coconut source)
                client = _coconut_match_set_name_client  #98 (line in Coconut source)
                session = _coconut_match_set_name_session  #98 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right([_Update(_coconut_partial(endSession, SessionID(client, session))),]))  #99 (line in Coconut source)

        if not _coconut_match_check_2:  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("app" not in _coconut_match_kwargs) and ("client" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_set_name_app = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_set_name_client = _coconut_match_args[1]  #100 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, SessionStart if TYPE_CHECKING or _coconut_type(SessionStart) is _coconut_type else _coconut_checkable(SessionStart)):  #100 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, SessionStart, 'SessionStart', 2)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_session = _coconut_match_temp_17[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_request = _coconut_match_temp_17[1]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_2 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #100 (line in Coconut source)
                        _coconut_match_check_2 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, SessionStart, 'SessionStart', 2, ())  #100 (line in Coconut source)
            if _coconut_match_check_2:  #100 (line in Coconut source)
                app = _coconut_match_set_name_app  #100 (line in Coconut source)
                client = _coconut_match_set_name_client  #100 (line in Coconut source)
                session = _coconut_match_set_name_session  #100 (line in Coconut source)
                request = _coconut_match_set_name_request  #100 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(_started, SessionID(client, session)), runAppStream(app, request))  #101 (line in Coconut source)



        if not _coconut_match_check_2:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _of_action', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #93 (line in Coconut source)




@_coconut_tco  #104 (line in Coconut source)
def _started(  #104 (line in Coconut source)
    session: SessionID,  #105 (line in Coconut source)
    found: GQLResult[(_coconut.typing.Tuple[_coconut.typing.Sequence[ResponseEvent], T.Any])]  #106 (line in Coconut source)
    ) -> _Outputs:  #107 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def _coconut_where_failed_0(errors: T.Any) -> _Outputs:  #108 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #109 (line in Coconut source)
            toApolloResponse(GqlError(), Just(session.sid), Just(Errors(list(errors)))))  #110 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_failed_0, None, lambda: {"T": lambda: T, "_Outputs": lambda: _Outputs})  #109 (line in Coconut source)


    if TYPE_CHECKING:  #113 (line in Coconut source)
        @_coconut_tco  #113 (line in Coconut source)
        def _coconut_where_subscribed_0(event: ResponseEvent) -> Either[bytes, _Output]:  #113 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #113 (line in Coconut source)
                if _coconut.isinstance(event, _coconut.unhandled_data_type(Publish, 1)[0] or Publish) or _coconut.isinstance(event, _coconut.unhandled_data_type(Subscribe, 2)[0] or Subscribe):  #113 (line in Coconut source)
                    pass  #113 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    _coconut.match_must_be_total(event)  #113 (line in Coconut source)
            _coconut_case_fields_6 = _coconut_match_fields(None, Publish, 'Publish', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
            _coconut_case_fields_7 = _coconut_match_fields(None, Subscribe, 'Subscribe', 2)  # type: _coconut_matched_fields  #118 (line in Coconut source)
            if _coconut.isinstance(event, Publish):  #115 (line in Coconut source)
                return T.cast(T.Any, _coconut_where_failed_0([  #115 (line in Coconut source)
                    asError("websocket can only handle subscriptions, not mutations"),]))  #116 (line in Coconut source)
            if _coconut.isinstance(event, Subscribe):  #118 (line in Coconut source)
                channel = _coconut.data_fields_tuple(_coconut.fields_of(Subscribe)(event))[0]  #118 (line in Coconut source)
                answer = _coconut.data_fields_tuple(_coconut.fields_of(Subscribe)(event))[1]  #118 (line in Coconut source)
                return Right(_Update(_coconut_partial(startSession, channel, answer, session)))  #119 (line in Coconut source)


            raise _coconut.NotImplementedError  #113 (line in Coconut source)
    else:  #113 (line in Coconut source)
        @_coconut_tco  #113 (line in Coconut source)
        @_coconut_match_params('1 event', {"event": 'ResponseEvent', "return": 'Either[bytes, _Output]'}, closure={"ResponseEvent": lambda: ResponseEvent, "Either": lambda: Either, "bytes": lambda: bytes, "_Output": lambda: _Output})  #113 (line in Coconut source)
        def _coconut_where_subscribed_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #113 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
            if not _coconut_match_check_3:  #115 (line in Coconut source)
                if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #115 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Publish if TYPE_CHECKING or _coconut_type(Publish) is _coconut_type else _coconut_checkable(Publish)):  #115 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Publish, 'Publish', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_3 = True  #115 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #115 (line in Coconut source)
                            _coconut_match_check_3 = None  #115 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_18, Publish, 'Publish', 1, ())  #115 (line in Coconut source)
                if _coconut_match_check_3:  #115 (line in Coconut source)

                    return _coconut_tail_call_of(T.cast)(T.Any, _coconut_where_failed_0([  #115 (line in Coconut source)
                        asError("websocket can only handle subscriptions, not mutations"),]))  #116 (line in Coconut source)

            if not _coconut_match_check_3:  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Subscribe if TYPE_CHECKING or _coconut_type(Subscribe) is _coconut_type else _coconut_checkable(Subscribe)):  #118 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Subscribe, 'Subscribe', 2)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_channel = _coconut_match_temp_21[0]  #118 (line in Coconut source)
                            _coconut_match_set_name_answer = _coconut_match_temp_21[1]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_3 = True  #118 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #118 (line in Coconut source)
                            _coconut_match_check_3 = None  #118 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_20, Subscribe, 'Subscribe', 2, ())  #118 (line in Coconut source)
                if _coconut_match_check_3:  #118 (line in Coconut source)
                    channel = _coconut_match_set_name_channel  #118 (line in Coconut source)
                    answer = _coconut_match_set_name_answer  #118 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_Update(_coconut_partial(startSession, channel, answer, session)))  #119 (line in Coconut source)



            if not _coconut_match_check_3:  #113 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def subscribed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #113 (line in Coconut source)




    if TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(mapM(_coconut_where_subscribed_0, events)) for [events, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #108 (line in Coconut source)
    else:  #108 (line in Coconut source)
        @_coconut_tco  #108 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #108 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_set_name_events = _coconut.unmatched  #108 (line in Coconut source)
                events = _coconut.unmatched  #108 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #108 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((events, _))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_args[0]  #108 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2)):  #108 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((events, _))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
            _coconut_match_set_name_events = _coconut_match_temp_22[0]  #108 (line in Coconut source)
            if _coconut_match_kwargs:  #108 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((events, _))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
            events = _coconut_match_set_name_events  #108 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #108 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((events, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)
            return _coconut_tail_call_of(mapM)(_coconut_where_subscribed_0, events)  #108 (line in Coconut source)

    return _coconut_tail_call_of(resultOr)(_coconut_where_failed_0, (((lambda _coconut_lambda_arg_0: ([(mapM(_coconut_where_subscribed_0, events)) for [events, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), found)  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #104 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def runStreamHTTP(publisher: _coconut.typing.Callable[[T.Any], T.Any], app: App, request: GQLRequest) -> T.Any:  #122 (line in Coconut source)
    """
    runStreamHTTP :: Monad m => (e -> m ()) -> App e m -> GQLRequest -> m GQLResponse
    -- publishes the events of a request, and answers it
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, runAppStream(app, request)), _coconut_lambda_partial(resultOr,  #127 (line in Coconut source)
        lambda errors: pure(Errors(list(errors))), _coconut_partial(_published, publisher)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStreamHTTP)  #122 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _published(publisher: _coconut.typing.Callable[[T.Any], T.Any], found: (_coconut.typing.Tuple[_coconut.typing.Sequence[ResponseEvent], T.Any])) -> T.Any:  #132 (line in Coconut source)
    (_coconut_where_events_0, _coconut_where_value_0) = found  #137 (line in Coconut source)


    if any(((isinstance)(event, Subscribe) for event in _coconut_where_events_0)):  #134 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Errors([asError("http server can't handle subscription"),]))  #133 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(mapM_(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.event) if TYPE_CHECKING else _coconut.operator.attrgetter("event")), (publisher, 0, False)), _coconut_where_events_0), pure(Data(_coconut_where_value_0)))  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_published)  #132 (line in Coconut source)


__all__ = [  #140 (line in Coconut source)
    "runStreamHTTP",  #141 (line in Coconut source)
    "runStreamWS",  #142 (line in Coconut source)
    "SubContext"]  #143 (line in Coconut source)
