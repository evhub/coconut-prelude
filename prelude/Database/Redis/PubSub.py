#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb59b9c59

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Database/Redis/PubSub.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.PubSub: messages that are sent to everyone who has subscribed
to a channel. There are three ways to receive them:

- pubSub(subscribe(["news"]), callback) uses a connection until the callback
  has unsubscribed from everything.
- pubSubForever has one connection for all of a program's subscriptions, which
  are kept in a PubSubController, where threads can add and remove them.
- withPubSub(conn, ["news"], [], receive => ...) gives a function an STM action
  that waits for the next message.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import asTypeOf  #15 (line in Coconut source)
from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import mappend  #15 (line in Coconut source)
from prelude.base.classes import pure  #15 (line in Coconut source)
from prelude.base.classes import seqM  #15 (line in Coconut source)
from prelude.base.classes import void  #15 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.types import either  #20 (line in Coconut source)
from prelude.base.types import maybe  #20 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrently  #21 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherCatch  #21 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherCatchSTM  #21 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import TBQueue  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import flushTBQueue  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar_  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTBQueue  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTQueueIO  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTBQueue  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTQueue  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTBQueue  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTQueue  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #24 (line in Coconut source)
from prelude.Control.Exception import finally_  #44 (line in Coconut source)
from prelude.Control.Exception import throwIO  #44 (line in Coconut source)
from prelude.Control.Monad import forever  #45 (line in Coconut source)
from prelude.Control.Monad import mapM_  #45 (line in Coconut source)
from prelude.Database.Redis.Connection import Connection  #46 (line in Coconut source)
from prelude.Database.Redis.Connection import withRawConnection  #46 (line in Coconut source)
from prelude.Database.Redis.Core import Redis  #47 (line in Coconut source)
from prelude.Database.Redis.Core import reRedis  #47 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #47 (line in Coconut source)
from prelude.Database.Redis.Protocol import MultiBulk  #48 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #48 (line in Coconut source)
from prelude.Database.Redis.Protocol import renderRequest  #48 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #49 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #49 (line in Coconut source)
from prelude.Database.Redis.Types import encode  #49 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #50 (line in Coconut source)
import prelude.Database.Redis.ProtocolPipelining as _PP  #51 (line in Coconut source)


# What to subscribe to:

#: the channels of a command; None is for not using the command at all, since
#: unsubscribing from no channels means all of them
if TYPE_CHECKING:  #58 (line in Coconut source)
    _Channels = _coconut.TypeAliasType("_Channels", '_coconut.typing.Optional[T.Tuple[bytes, ...]]')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _Channels = _coconut_type_alias('_Channels', '_coconut.typing.Optional[T.Tuple[bytes, ...]]', _coconut.globals())  #58 (line in Coconut source)



def _joined(xs: _Channels, ys: _Channels) -> _Channels:  #61 (line in Coconut source)
    return (ys if xs is None else xs if ys is None else (*xs, *ys))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #61 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _unjoined(xs: _Channels, ys: _Channels) -> _Channels:  #66 (line in Coconut source)
    if () in (xs, ys):  #67 (line in Coconut source)
        return ()  #67 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(xs, ys)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unjoined)  #66 (line in Coconut source)


class PubSub(_coconut.NamedTuple("PubSub", [("subs", '_Channels'), ("unsubs", '_Channels'), ("psubs", '_Channels'), ("punsubs", '_Channels')])):  #71 (line in Coconut source)
    """
    data PubSub
    -- changes to what a connection is subscribed to, which can be combined with
    --  <>. mempty, or PubSub(), changes nothing
    """  #81 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('subs', 'unsubs', 'psubs', 'punsubs')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        subs: _Channels  #71 (line in Coconut source)
        unsubs: _Channels  #71 (line in Coconut source)
        psubs: _Channels  #71 (line in Coconut source)
        punsubs: _Channels  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (subs, unsubs, psubs, punsubs,) = _coconut.data_field_getters(4)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    def __new__(cls,  #71 (line in Coconut source)
        subs: _Channels=None,  #72 (line in Coconut source)
        unsubs: _Channels=None,  #73 (line in Coconut source)
        psubs: _Channels=None,  #74 (line in Coconut source)
        punsubs: _Channels=None):  #75 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (subs, unsubs, psubs, punsubs))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #71 (line in Coconut source)
        _field_defaults = {"subs": __new__.__defaults__[0], "unsubs": __new__.__defaults__[1], "psubs": __new__.__defaults__[2], "punsubs": __new__.__defaults__[3]}  #71 (line in Coconut source)

    @staticmethod  #82 (line in Coconut source)
    def __mempty__() -> PubSub:  #83 (line in Coconut source)
        return PubSub()  #83 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> PubSub:  #85 (line in Coconut source)
        return (PubSub(  #86 (line in Coconut source)
                _joined(self.subs, other.subs),  #87 (line in Coconut source)
                _unjoined(self.unsubs, other.unsubs),  #88 (line in Coconut source)
                _joined(self.psubs, other.psubs),  #89 (line in Coconut source)
                _unjoined(self.punsubs, other.punsubs)) if  #90 (line in Coconut source)
            (isinstance)(other, PubSub) else self)  #91 (line in Coconut source)


    def requests(self) -> T.List[_coconut.typing.Sequence[bytes]]:  #94 (line in Coconut source)
        """The commands for them."""  #95 (line in Coconut source)
        return [  #96 (line in Coconut source)
            (name, *channels)  #97 (line in Coconut source)
            for name, channels in zip(_COMMANDS, self)  #98 (line in Coconut source)
            if channels is not None]  #99 (line in Coconut source)


    def awaited(self) -> int:  #102 (line in Coconut source)
        return len((() if (__coconut_none_coalesce_0__ := self.subs) is None else __coconut_none_coalesce_0__)) + len((() if (__coconut_none_coalesce_1__ := self.psubs) is None else __coconut_none_coalesce_1__))  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('subs', 'unsubs', 'psubs', 'punsubs'))  #102 (line in Coconut source)

_COMMANDS = (b"SUBSCRIBE", b"UNSUBSCRIBE", b"PSUBSCRIBE", b"PUNSUBSCRIBE")  #105 (line in Coconut source)


def _encoded(channels: _coconut.typing.Iterable[ByteString]) -> T.Tuple[bytes, ...]:  #108 (line in Coconut source)
    return tuple(  #108 (line in Coconut source)
        map(encode, channels))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #108 (line in Coconut source)


def subscribe(channels: _coconut.typing.Sequence[ByteString]) -> PubSub:  #113 (line in Coconut source)
    """
    subscribe :: [ByteString] -> PubSub
    """  #116 (line in Coconut source)
    return PubSub(subs=_encoded(channels) or None)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subscribe)  #113 (line in Coconut source)


def unsubscribe(channels: _coconut.typing.Sequence[ByteString]) -> PubSub:  #120 (line in Coconut source)
    """
    unsubscribe :: [ByteString] -> PubSub
    -- from every channel, if there aren't any here
    """  #124 (line in Coconut source)
    return PubSub(unsubs=_encoded(channels))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsubscribe)  #120 (line in Coconut source)


def psubscribe(patterns: _coconut.typing.Sequence[ByteString]) -> PubSub:  #128 (line in Coconut source)
    """
    psubscribe :: [ByteString] -> PubSub
    -- to all channels whose names match a pattern, such as "news.*"
    """  #132 (line in Coconut source)
    return PubSub(psubs=_encoded(patterns) or None)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(psubscribe)  #128 (line in Coconut source)


def punsubscribe(patterns: _coconut.typing.Sequence[ByteString]) -> PubSub:  #136 (line in Coconut source)
    """
    punsubscribe :: [ByteString] -> PubSub
    -- from every pattern, if there aren't any here
    """  #140 (line in Coconut source)
    return PubSub(punsubs=_encoded(patterns))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(punsubscribe)  #136 (line in Coconut source)


def _dropped(channels: _coconut.typing.Sequence[bytes], patterns: _coconut.typing.Sequence[bytes]) -> PubSub:  #144 (line in Coconut source)
    """Unsubscribe from these only, even if there aren't any."""  #145 (line in Coconut source)
    return PubSub(unsubs=tuple(channels) or None, punsubs=tuple(patterns) or None)  #146 (line in Coconut source)


# Messages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dropped)  #144 (line in Coconut source)


class _coconut_union_Message(_coconut.union_base):  #152 (line in Coconut source)
    """
    data Message = Message  {msgChannel, msgMessage :: ByteString}
                 | PMessage {msgPattern, msgChannel, msgMessage :: ByteString}
    -- (Haskell's Message constructor is a ChannelMessage here)
    """  #157 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    if TYPE_CHECKING:  #152 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChannelMessage], _coconut.typing.Type[PMessage]], ...]]'  #152 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Message]]'  #152 (line in Coconut source)
    else:  #152 (line in Coconut source)
        _coconut_union_variants = ('ChannelMessage', 'PMessage')  #152 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Message = _coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #152 (line in Coconut source)
class ChannelMessage(_coconut_union_Message, _coconut.NamedTuple("ChannelMessage", [("msgChannel", 'bytes'), ("msgMessage", 'bytes')]), _coconut.union_variant):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('msgChannel', 'msgMessage')  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        msgChannel: bytes  #158 (line in Coconut source)
        msgMessage: bytes  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msgChannel, msgMessage,) = _coconut.data_field_getters(2)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msgChannel', 'msgMessage'))  #158 (line in Coconut source)
class PMessage(_coconut_union_Message, _coconut.NamedTuple("PMessage", [("msgPattern", 'bytes'), ("msgChannel", 'bytes'), ("msgMessage", 'bytes')]), _coconut.union_variant):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('msgPattern', 'msgChannel', 'msgMessage')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        msgPattern: bytes  #159 (line in Coconut source)
        msgChannel: bytes  #159 (line in Coconut source)
        msgMessage: bytes  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msgPattern, msgChannel, msgMessage,) = _coconut.data_field_getters(3)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msgPattern', 'msgChannel', 'msgMessage'))  #159 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    Message = ChannelMessage | PMessage  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (ChannelMessage, PMessage)  #152 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #152 (line in Coconut source)
    Message = _coconut_union_Message  #152 (line in Coconut source)

class _coconut_union__PubSubReply(_coconut.union_base):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    if TYPE_CHECKING:  #162 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Subscribed], _coconut.typing.Type[_PSubscribed], _coconut.typing.Type[_Unsubscribed], _coconut.typing.Type[_PUnsubscribed], _coconut.typing.Type[_Msg]], ...]]'  #162 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__PubSubReply]]'  #162 (line in Coconut source)
    else:  #162 (line in Coconut source)
        _coconut_union_variants = ('_Subscribed', '_PSubscribed', '_Unsubscribed', '_PUnsubscribed', '_Msg')  #162 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__PubSubReply = _coconut.class_named(_coconut_py_str('_PubSubReply'))(_coconut_union__PubSubReply)  #162 (line in Coconut source)
class _Subscribed(_coconut_union__PubSubReply, _coconut.NamedTuple("_Subscribed", [("channel", 'bytes')]), _coconut.union_variant):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('channel',)  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        channel: bytes  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (channel,) = _coconut.data_field_getters(1)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('channel',))  #163 (line in Coconut source)
class _PSubscribed(_coconut_union__PubSubReply, _coconut.NamedTuple("_PSubscribed", [("pattern", 'bytes')]), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('pattern',)  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        pattern: bytes  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #164 (line in Coconut source)
class _Unsubscribed(_coconut_union__PubSubReply, _coconut.NamedTuple("_Unsubscribed", [("channel", 'bytes'), ("left", 'int')]), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('channel', 'left')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        channel: bytes  #165 (line in Coconut source)
        left: int  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (channel, left,) = _coconut.data_field_getters(2)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('channel', 'left'))  #165 (line in Coconut source)
class _PUnsubscribed(_coconut_union__PubSubReply, _coconut.NamedTuple("_PUnsubscribed", [("pattern", 'bytes'), ("left", 'int')]), _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('pattern', 'left')  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        pattern: bytes  #166 (line in Coconut source)
        left: int  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern, left,) = _coconut.data_field_getters(2)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern', 'left'))  #166 (line in Coconut source)
class _Msg(_coconut_union__PubSubReply, _coconut.NamedTuple("_Msg", [("message", 'Message')]), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('message',)  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        message: Message  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #167 (line in Coconut source)


if TYPE_CHECKING:  #162 (line in Coconut source)
    _PubSubReply = _Subscribed | _PSubscribed | _Unsubscribed | _PUnsubscribed | _Msg  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    _coconut_union__PubSubReply.__union_variants__ = (_Subscribed, _PSubscribed, _Unsubscribed, _PUnsubscribed, _Msg)  #162 (line in Coconut source)
    _coconut_union__PubSubReply.__union__ = _coconut_union__PubSubReply  #162 (line in Coconut source)
    _PubSubReply = _coconut_union__PubSubReply  #162 (line in Coconut source)

_KINDS: dict[bytes, (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])] = {  #170 (line in Coconut source)
    b"message": (_coconut_base_compose(ChannelMessage, (_Msg, 0, False)), (bytes, bytes)),  #171 (line in Coconut source)
    b"pmessage": (_coconut_base_compose(PMessage, (_Msg, 0, False)), (bytes, bytes, bytes)),  #172 (line in Coconut source)
    b"subscribe": (lambda name, _: _Subscribed(name), (bytes, int)),  #173 (line in Coconut source)
    b"psubscribe": (lambda name, _: _PSubscribed(name), (bytes, int)),  #174 (line in Coconut source)
    # (without a name if it wasn't subscribed to anything)
    b"unsubscribe": (  #176 (line in Coconut source)
        lambda name, left: _Unsubscribed(maybe(b"", ident, name), left), (Maybe[bytes], int)),  #177 (line in Coconut source)
    b"punsubscribe": (  #179 (line in Coconut source)
        lambda name, left: _PUnsubscribed(maybe(b"", ident, name), left),  #180 (line in Coconut source)
        (Maybe[bytes], int))}  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _decodeMsg(reply: Reply) -> _PubSubReply:  #186 (line in Coconut source)
    _coconut_case_match_to_0 = reply  #187 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #188 (line in Coconut source)
    if TYPE_CHECKING:  #188 (line in Coconut source)
        _coconut_match_set_name_kind = _coconut_sentinel  #188 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #188 (line in Coconut source)
        kind = _coconut_sentinel  #188 (line in Coconut source)
        rest = _coconut_sentinel  #188 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, MultiBulk):  #188 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #188 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #188 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Just):  #188 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                if (_coconut_match_temp_2 is not None) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_2[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_2[0], _coconut.abc.Iterable))):  #188 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut.list(_coconut_match_temp_2[0])  #188 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_3) >= 1:  #188 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_3[0]  #188 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[1:]  #188 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_4  #188 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #188 (line in Coconut source)
    if _coconut_case_match_check_0:  #188 (line in Coconut source)
        kind = _coconut_match_set_name_kind  #188 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #188 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_2[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_2[0], _coconut.str_like_types))):  #188 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case MultiBulk(Just([kind, *rest]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #188 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #188 (line in Coconut source)
        make, types = _KINDS.get(  #189 (line in Coconut source)
            either(const(b""), ident, decode(bytes, kind)), (None, ()))  #190 (line in Coconut source)
        values = [decode(tp, r) for tp, r in zip(types, rest)]  #192 (line in Coconut source)
        if make is not None and all(((isinstance)(value, Right) for value in values)):  #193 (line in Coconut source)
            return _coconut_tail_call_of(make)(*(value[0] for value in values))  #194 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #195 (line in Coconut source)
        pass  #196 (line in Coconut source)
    raise ValueError(f"Hedis: expected pub/sub-message but got: {reply!r}")  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decodeMsg)  #186 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def publish(channel: ByteString, message: ByteString) -> Redis[Either[Reply, int]]:  #200 (line in Coconut source)
    """
    publish :: RedisCtx m f => ByteString -> ByteString -> m (f Integer)
    -- sends a message to a channel, resulting in how many received it
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["PUBLISH", channel, message])  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(publish)  #200 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _change(conn: _PP.Connection, changes: PubSub) -> IO[Unit]:  #208 (line in Coconut source)
    """Send the commands for some changes."""  #209 (line in Coconut source)
    _coconut_where_hook_0 = conn.hooks.sendPubSubHook  #211 (line in Coconut source)


    # One connection for one callback:


    return _coconut_tail_call_of(mapM_)(_coconut_where_hook_0(_coconut_base_compose(renderRequest, (_coconut_partial(_PP.send, conn), 0, False))), changes.requests())  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change)  #208 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def pubSub(initial: PubSub, callback: _coconut.typing.Callable[[Message], IO[PubSub]]) -> Redis[Unit]:  #217 (line in Coconut source)
    """
    pubSub :: PubSub -> (Message -> IO PubSub) -> Redis ()
    -- listens to published messages: the callback is given each one, and
    --  results in what to subscribe to or unsubscribe from next. This goes on
    --  until it isn't subscribed to anything anymore
    """  #223 (line in Coconut source)
    _coconut_where_changes_0 = _as_changes(initial)  #229 (line in Coconut source)


    if _coconut_where_changes_0 == PubSub():  #224 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #224 (line in Coconut source)
    return _coconut_tail_call_of(reRedis)(ReaderT(  #224 (line in Coconut source)
        lambda env: _listening(  #225 (line in Coconut source)
            env.anyConnection, env.hooks.callbackHook(callback), _coconut_where_changes_0, 0)))  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pubSub)  #217 (line in Coconut source)


@do  #232 (line in Coconut source)
async def _listening(  #233 (line in Coconut source)
    conn: _PP.Connection,  #234 (line in Coconut source)
    callback: _coconut.typing.Callable[[Message], IO[PubSub]],  #235 (line in Coconut source)
    changes: PubSub,  #236 (line in Coconut source)
    pending: int  #237 (line in Coconut source)
    ) -> IO[Unit]:  #238 (line in Coconut source)
    await _change(conn, changes)  #239 (line in Coconut source)
    return _received(conn, callback, pending + changes.awaited())  #240 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listening)  #232 (line in Coconut source)


@do  #243 (line in Coconut source)
async def _received(  #244 (line in Coconut source)
    conn: _PP.Connection,  #245 (line in Coconut source)
    callback: _coconut.typing.Callable[[Message], IO[PubSub]],  #246 (line in Coconut source)
    pending: int  #247 (line in Coconut source)
    ) -> IO[Unit]:  #248 (line in Coconut source)
    """Handle replies, where so many subscriptions haven't been confirmed yet."""  #249 (line in Coconut source)
    _coconut_case_match_to_1 = await fmap(_decodeMsg, _PP.recv(conn))  #250 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #251 (line in Coconut source)
    if TYPE_CHECKING:  #251 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #251 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #251 (line in Coconut source)
        message = _coconut_sentinel  #251 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Msg):  #251 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Msg and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Msg, '_Msg', 1)  #251 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #251 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_5[0]  #251 (line in Coconut source)
            _coconut_case_match_check_1 = True  #251 (line in Coconut source)
    if _coconut_case_match_check_1:  #251 (line in Coconut source)
        message = _coconut_match_set_name_message  #251 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #251 (line in Coconut source)
        changes = await callback(message)  #252 (line in Coconut source)
        return _listening(conn, callback, _as_changes(changes), pending)  #253 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #254 (line in Coconut source)
        if TYPE_CHECKING:  #254 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #254 (line in Coconut source)
        _coconut_case_match_check_1 = True  #254 (line in Coconut source)
        if _coconut_case_match_check_1:  #254 (line in Coconut source)
            _coconut_case_match_check_1 = False  #254 (line in Coconut source)
            if not _coconut_case_match_check_1:  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _Subscribed):  #254 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_1, _Subscribed, '_Subscribed', 0, star=True)  #254 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #254 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #254 (line in Coconut source)

            if not _coconut_case_match_check_1:  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _PSubscribed):  #254 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_1, _PSubscribed, '_PSubscribed', 0, star=True)  #254 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #254 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #254 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #254 (line in Coconut source)
            return _received(conn, callback, pending - 1)  #255 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #256 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #256 (line in Coconut source)
            left = _coconut_sentinel  #256 (line in Coconut source)
        _coconut_case_match_check_1 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_1:  #256 (line in Coconut source)
            _coconut_case_match_check_1 = False  #256 (line in Coconut source)
            if not _coconut_case_match_check_1:  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _Unsubscribed):  #256 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Unsubscribed and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Unsubscribed, '_Unsubscribed', 2)  #256 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #256 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_8[1]  #256 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #256 (line in Coconut source)
                if _coconut_case_match_check_1:  #256 (line in Coconut source)
                    left = _coconut_match_set_name_left  #256 (line in Coconut source)

            if not _coconut_case_match_check_1:  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _PUnsubscribed):  #256 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _PUnsubscribed and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _PUnsubscribed, '_PUnsubscribed', 2)  #256 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #256 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_9[1]  #256 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #256 (line in Coconut source)
                if _coconut_case_match_check_1:  #256 (line in Coconut source)
                    left = _coconut_match_set_name_left  #256 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #256 (line in Coconut source)
            return (  #257 (line in Coconut source)
                pure(())  #258 (line in Coconut source)
                if left == 0 and pending == 0  #259 (line in Coconut source)
                else _received(conn, callback, pending))  #260 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #250 (line in Coconut source)
        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #250 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Msg) or _coconut.isinstance(_coconut_case_match_to_1, _Subscribed) or _coconut.isinstance(_coconut_case_match_to_1, _PSubscribed) or _coconut.isinstance(_coconut_case_match_to_1, _Unsubscribed) or _coconut.isinstance(_coconut_case_match_to_1, _PUnsubscribed):  #250 (line in Coconut source)
                _coconut.match_already_handled()  #250 (line in Coconut source)
            else:  #250 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #250 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_received)  #243 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _as_changes(changes: T.Any) -> PubSub:  #264 (line in Coconut source)
    return _coconut_tail_call_of((mappend))(PubSub(), changes)  #264 (line in Coconut source)


# One connection for everything:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_changes)  #264 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    RedisChannel = _coconut.TypeAliasType("RedisChannel", 'ByteString')  # type: _coconut.typing.TypeAlias  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    RedisChannel = _coconut_type_alias('RedisChannel', 'ByteString', _coconut.globals())  #269 (line in Coconut source)

if TYPE_CHECKING:  #270 (line in Coconut source)
    RedisPChannel = _coconut.TypeAliasType("RedisPChannel", 'ByteString')  # type: _coconut.typing.TypeAlias  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    RedisPChannel = _coconut_type_alias('RedisPChannel', 'ByteString', _coconut.globals())  #270 (line in Coconut source)

if TYPE_CHECKING:  #271 (line in Coconut source)
    MessageCallback = _coconut.TypeAliasType("MessageCallback", '_coconut.typing.Callable[[bytes], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    MessageCallback = _coconut_type_alias('MessageCallback', '_coconut.typing.Callable[[bytes], IO[T.Any]]', _coconut.globals())  #271 (line in Coconut source)

if TYPE_CHECKING:  #272 (line in Coconut source)
    PMessageCallback = _coconut.TypeAliasType("PMessageCallback", '_coconut.typing.Callable[[bytes, bytes], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #272 (line in Coconut source)
else:  #272 (line in Coconut source)
    PMessageCallback = _coconut_type_alias('PMessageCallback', '_coconut.typing.Callable[[bytes, bytes], IO[T.Any]]', _coconut.globals())  #272 (line in Coconut source)

if TYPE_CHECKING:  #273 (line in Coconut source)
    UnregisterCallbacksAction = _coconut.TypeAliasType("UnregisterCallbacksAction", 'IO[Unit]')  # type: _coconut.typing.TypeAlias  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    UnregisterCallbacksAction = _coconut_type_alias('UnregisterCallbacksAction', 'IO[Unit]', _coconut.globals())  #273 (line in Coconut source)


if TYPE_CHECKING:  #275 (line in Coconut source)
    _Callbacks = _coconut.TypeAliasType("_Callbacks", 'T.Mapping[bytes, T.Tuple[(_coconut.typing.Tuple[int, T.Any]), ...]]')  # type: _coconut.typing.TypeAlias  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    _Callbacks = _coconut_type_alias('_Callbacks', 'T.Mapping[bytes, T.Tuple[(_coconut.typing.Tuple[int, T.Any]), ...]]', _coconut.globals())  #275 (line in Coconut source)



class _ChannelData(_coconut.NamedTuple("_ChannelData", [("subscribed", 'TVar[_Callbacks]'), ("toSubscribe", 'TVar[frozenset[bytes]]'), ("toRemove", 'TVar[frozenset[bytes]]')])):  #278 (line in Coconut source)
    """
    The callbacks of each channel, and the channels that Redis hasn't
    confirmed yet that it's subscribed to, or not anymore.
    """  #286 (line in Coconut source)


    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ('subscribed', 'toSubscribe', 'toRemove')  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        subscribed: TVar[_Callbacks]  #278 (line in Coconut source)
        toSubscribe: TVar[frozenset[bytes]]  #278 (line in Coconut source)
        toRemove: TVar[frozenset[bytes]]  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (subscribed, toSubscribe, toRemove,) = _coconut.data_field_getters(3)  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('subscribed', 'toSubscribe', 'toRemove'))  #278 (line in Coconut source)

class PubSubController(_coconut.NamedTuple("PubSubController", [("changes", 'TBQueue[PubSub]'), ("channels", '_ChannelData'), ("patterns", '_ChannelData'), ("lastUsedCallbackId", 'TVar[int]')])):  #289 (line in Coconut source)
    """
    data PubSubController
    -- which callbacks are registered for which channels
    """  #298 (line in Coconut source)

    __slots__ = ()  #289 (line in Coconut source)
    _coconut_is_data = True  #289 (line in Coconut source)
    __match_args__ = ('changes', 'channels', 'patterns', 'lastUsedCallbackId')  #289 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #289 (line in Coconut source)
    def __eq__(self, other):  #289 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #289 (line in Coconut source)
    def __hash__(self):  #289 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #289 (line in Coconut source)
    if not TYPE_CHECKING:  #289 (line in Coconut source)
        changes: TBQueue[PubSub]  #289 (line in Coconut source)
        channels: _ChannelData  #289 (line in Coconut source)
        patterns: _ChannelData  #289 (line in Coconut source)
        lastUsedCallbackId: TVar[int]  #289 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #289 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #289 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #289 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #289 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (changes, channels, patterns, lastUsedCallbackId,) = _coconut.data_field_getters(4)  #289 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #289 (line in Coconut source)

    def __repr__(self) -> str:  #300 (line in Coconut source)
        return "<PubSubController>"  #300 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('changes', 'channels', 'patterns', 'lastUsedCallbackId'))  #300 (line in Coconut source)

@do  #303 (line in Coconut source)
async def _newChannelData(initial: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, T.Any])]) -> STM[_ChannelData]:  #304 (line in Coconut source)
    subscribed = await newTVar(_added({}, 0, initial))  #305 (line in Coconut source)
    subscribing = await newTVar(frozenset())  #306 (line in Coconut source)
    removing = await newTVar(frozenset())  #307 (line in Coconut source)
    return pure(_ChannelData(subscribed, subscribing, removing))  #308 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newChannelData)  #303 (line in Coconut source)


def _added(  #311 (line in Coconut source)
    callbacks: _Callbacks,  #312 (line in Coconut source)
    ident_: int,  #313 (line in Coconut source)
    new: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, T.Any])]  #314 (line in Coconut source)
    ) -> _Callbacks:  #315 (line in Coconut source)
    if TYPE_CHECKING:  #316 (line in Coconut source)
        _coconut_lambda_0 = (lambda seen, _coconut_lambda_arg_1: ([(frozendict({  #317 (line in Coconut source)
                **seen, name: (*seen.get(name, ()), (ident_, callback))})) for  #318 (line in Coconut source)
            [name, callback] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #317 (line in Coconut source)
    else:  #316 (line in Coconut source)
        @_coconut_tco  #316 (line in Coconut source)
        @_coconut_match_params('2 seen, _coconut_match_arg_1')  #316 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #316 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #316 (line in Coconut source)
                _coconut_match_set_name_callback = _coconut_sentinel  #316 (line in Coconut source)
                seen = _coconut_sentinel  #316 (line in Coconut source)
                name = _coconut_sentinel  #316 (line in Coconut source)
                callback = _coconut_sentinel  #316 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("seen" not in _coconut_match_kwargs)):  #316 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (seen, (name, callback))', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_match_args[0]  #316 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[1]  #316 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #316 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (seen, (name, callback))', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_10[0]  #316 (line in Coconut source)
            _coconut_match_set_name_callback = _coconut_match_temp_10[1]  #316 (line in Coconut source)
            if _coconut_match_kwargs:  #316 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (seen, (name, callback))', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)
            seen = _coconut_match_set_name_seen  #316 (line in Coconut source)
            name = _coconut_match_set_name_name  #316 (line in Coconut source)
            callback = _coconut_match_set_name_callback  #316 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #316 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (seen, (name, callback))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #316 (line in Coconut source)
            return _coconut_tail_call_of(frozendict)({  #317 (line in Coconut source)
                    **seen, name: (*seen.get(name, ()), (ident_, callback))})  #318 (line in Coconut source)

    return reduce(  #316 (line in Coconut source)
        (((lambda seen, _coconut_lambda_arg_1: ([(frozendict({  #317 (line in Coconut source)
            **seen, name: (*seen.get(name, ()), (ident_, callback))})) for  #318 (line in Coconut source)
        [name, callback] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #317 (line in Coconut source)
        [(encode(channel), callback) for channel, callback in new],  #320 (line in Coconut source)
        frozendict(callbacks))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_added)  #311 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def newPubSubController(  #325 (line in Coconut source)
    channels: _coconut.typing.Sequence[(_coconut.typing.Tuple[RedisChannel, MessageCallback])],  #326 (line in Coconut source)
    patterns: _coconut.typing.Sequence[(_coconut.typing.Tuple[RedisPChannel, PMessageCallback])]  #327 (line in Coconut source)
    ) -> IO[PubSubController]:  #328 (line in Coconut source)
    """
    newPubSubController :: MonadIO m => [(RedisChannel, MessageCallback)] -> [(RedisPChannel, PMessageCallback)] -> m PubSubController
    -- with the first subscriptions: to channels, and to patterns
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_new_controller(channels, patterns))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newPubSubController)  #325 (line in Coconut source)


@do  #336 (line in Coconut source)
async def _new_controller(channels: T.Any, patterns: T.Any) -> STM[PubSubController]:  #337 (line in Coconut source)
    changes = await newTBQueue(10)  #338 (line in Coconut source)
    last = await newTVar(0)  #339 (line in Coconut source)
    of_channels = await _newChannelData(channels)  #340 (line in Coconut source)
    of_patterns = await _newChannelData(patterns)  #341 (line in Coconut source)
    return pure(PubSubController(changes, of_channels, of_patterns, last))  #342 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_controller)  #336 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def currentChannels(ctrl: PubSubController) -> IO[_coconut.typing.Sequence[bytes]]:  #345 (line in Coconut source)
    """
    currentChannels :: MonadIO m => PubSubController -> m [RedisChannel]
    -- the channels that have callbacks
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(list, readTVarIO(ctrl.channels.subscribed))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(currentChannels)  #345 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def currentPChannels(ctrl: PubSubController) -> IO[_coconut.typing.Sequence[bytes]]:  #353 (line in Coconut source)
    """
    currentPChannels :: MonadIO m => PubSubController -> m [RedisPChannel]
    -- the patterns that have callbacks
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(list, readTVarIO(ctrl.patterns.subscribed))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(currentPChannels)  #353 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def pendingChannels(ctrl: PubSubController) -> IO[frozenset[bytes]]:  #361 (line in Coconut source)
    """
    pendingChannels :: MonadIO m => PubSubController -> m (HashSet RedisChannel)
    -- the channels that Redis hasn't confirmed yet
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO)(ctrl.channels.toSubscribe)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pendingChannels)  #361 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def pendingPatternChannels(ctrl: PubSubController) -> IO[frozenset[bytes]]:  #369 (line in Coconut source)
    """
    pendingPatternChannels :: MonadIO m => PubSubController -> m (HashSet RedisPChannel)
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO)(ctrl.patterns.toSubscribe)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pendingPatternChannels)  #369 (line in Coconut source)


@do  #376 (line in Coconut source)
async def _add_to(  #377 (line in Coconut source)
    data_: _ChannelData,  #378 (line in Coconut source)
    ident_: int,  #379 (line in Coconut source)
    new: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, T.Any])]  #380 (line in Coconut source)
    ) -> STM[T.List[bytes]]:  #381 (line in Coconut source)
    """Register callbacks, resulting in the channels that are new."""  #382 (line in Coconut source)
    callbacks = await readTVar(data_.subscribed)  #383 (line in Coconut source)
    pending = await readTVar(data_.toSubscribe)  #384 (line in Coconut source)
    unknown = [  #385 (line in Coconut source)
        name for name in dict.fromkeys((encode(channel) for channel, _ in new))  #386 (line in Coconut source)
        if name not in callbacks and name not in pending]  #387 (line in Coconut source)
    await writeTVar(data_.subscribed, _added(callbacks, ident_, new))  #389 (line in Coconut source)
    await writeTVar(data_.toSubscribe, pending | set(unknown))  #390 (line in Coconut source)
    return pure(unknown)  #391 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_to)  #376 (line in Coconut source)


@do  #394 (line in Coconut source)
async def _add(ctrl: PubSubController, channels: T.Any, patterns: T.Any) -> STM[int]:  #395 (line in Coconut source)
    ident_ = await fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), readTVar(ctrl.lastUsedCallbackId))  #396 (line in Coconut source)
    await writeTVar(ctrl.lastUsedCallbackId, ident_)  #397 (line in Coconut source)
    new = await _add_to(ctrl.channels, ident_, channels)  #398 (line in Coconut source)
    new_patterns = await _add_to(ctrl.patterns, ident_, patterns)  #399 (line in Coconut source)
    await writeTBQueue(ctrl.changes, (mappend)(subscribe(new), psubscribe(new_patterns)))  #400 (line in Coconut source)
    return pure(ident_)  #401 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #394 (line in Coconut source)


@do  #404 (line in Coconut source)
async def addChannels(  #405 (line in Coconut source)
    ctrl: PubSubController,  #406 (line in Coconut source)
    channels: _coconut.typing.Sequence[(_coconut.typing.Tuple[RedisChannel, MessageCallback])],  #407 (line in Coconut source)
    patterns: _coconut.typing.Sequence[(_coconut.typing.Tuple[RedisPChannel, PMessageCallback])]  #408 (line in Coconut source)
    ) -> IO[UnregisterCallbacksAction]:  #409 (line in Coconut source)
    """
    addChannels :: MonadIO m => PubSubController -> [(RedisChannel, MessageCallback)] -> [(RedisPChannel, PMessageCallback)] -> m UnregisterCallbacksAction
    -- adds callbacks, resulting in an action that removes them again (and no
    --  others, even of the same channels)
    """  #414 (line in Coconut source)
    if not channels and not patterns:  #415 (line in Coconut source)
        return pure((asTypeOf)(pure(()), _NOTHING))  #416 (line in Coconut source)
    ident_ = await atomically(_add(ctrl, channels, patterns))  #417 (line in Coconut source)
    return pure(atomically(_unregister(ctrl, channels, patterns, ident_)))  #418 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(addChannels)  #404 (line in Coconut source)


_NOTHING: IO[Unit] = IO(lambda: ())  #421 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #421 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def _waiting_for(var: TVar[frozenset[bytes]], names: _coconut.typing.Iterable[bytes]) -> STM[Unit]:  #424 (line in Coconut source)
    """Wait until none of these are in a set."""  #425 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(var), (lambda left: pure(()) if left.isdisjoint(names) else retry))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_waiting_for)  #424 (line in Coconut source)


@do  #429 (line in Coconut source)
async def addChannelsAndWait(  #430 (line in Coconut source)
    ctrl: PubSubController,  #431 (line in Coconut source)
    channels: _coconut.typing.Sequence[(_coconut.typing.Tuple[RedisChannel, MessageCallback])],  #432 (line in Coconut source)
    patterns: _coconut.typing.Sequence[(_coconut.typing.Tuple[RedisPChannel, PMessageCallback])]  #433 (line in Coconut source)
    ) -> IO[UnregisterCallbacksAction]:  #434 (line in Coconut source)
    """
    addChannelsAndWait :: MonadIO m => PubSubController -> [(RedisChannel, MessageCallback)] -> [(RedisPChannel, PMessageCallback)] -> m UnregisterCallbacksAction
    -- addChannels, waiting until Redis has confirmed them. (This waits forever
    --  if pubSubForever isn't running)
    """  #439 (line in Coconut source)
    unregister = await addChannels(ctrl, channels, patterns)  #440 (line in Coconut source)
    await atomically(  #441 (line in Coconut source)
        (seqM)(_waiting_for(  #443 (line in Coconut source)
        ctrl.channels.toSubscribe, _encoded((name for name, _ in channels))),  #442 (line in Coconut source)
        _waiting_for(  #443 (line in Coconut source)
            ctrl.patterns.toSubscribe, _encoded((name for name, _ in patterns)))))  #444 (line in Coconut source)
    return pure(unregister)  #447 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(addChannelsAndWait)  #429 (line in Coconut source)


@do  #450 (line in Coconut source)
async def _remove_from(  #451 (line in Coconut source)
    data_: _ChannelData,  #452 (line in Coconut source)
    channels: _coconut.typing.Sequence[ByteString]  #453 (line in Coconut source)
    ) -> STM[T.List[bytes]]:  #454 (line in Coconut source)
    callbacks = await readTVar(data_.subscribed)  #455 (line in Coconut source)
    pending = await readTVar(data_.toSubscribe)  #456 (line in Coconut source)
    known = [name for name in _encoded(channels) if name in callbacks or name in pending]  #457 (line in Coconut source)
    await writeTVar(data_.subscribed, _without(callbacks, known))  #458 (line in Coconut source)
    await writeTVar(data_.toSubscribe, pending.difference(known))  #459 (line in Coconut source)
    await modifyTVar_(data_.toRemove, _coconut.operator.methodcaller("union", known))  #460 (line in Coconut source)
    return pure(known)  #461 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_from)  #450 (line in Coconut source)


@_coconut_tco  #464 (line in Coconut source)
def _without(callbacks: _Callbacks, names: _coconut.typing.Sequence[bytes]) -> _Callbacks:  #464 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #464 (line in Coconut source)
        name: funcs for name, funcs in callbacks.items() if name not in names})  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #464 (line in Coconut source)


@do  #469 (line in Coconut source)
async def _remove(  #470 (line in Coconut source)
    ctrl: PubSubController,  #471 (line in Coconut source)
    channels: _coconut.typing.Sequence[ByteString],  #472 (line in Coconut source)
    patterns: _coconut.typing.Sequence[ByteString]  #473 (line in Coconut source)
    ) -> STM[(_coconut.typing.Tuple[_coconut.typing.Sequence[bytes], _coconut.typing.Sequence[bytes]])]:  #474 (line in Coconut source)
    old = await _remove_from(ctrl.channels, channels)  #475 (line in Coconut source)
    old_patterns = await _remove_from(ctrl.patterns, patterns)  #476 (line in Coconut source)
    await writeTBQueue(ctrl.changes, _dropped(old, old_patterns))  #477 (line in Coconut source)
    return pure((old, old_patterns))  #478 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove)  #469 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def removeChannels(  #481 (line in Coconut source)
    ctrl: PubSubController,  #482 (line in Coconut source)
    channels: _coconut.typing.Sequence[RedisChannel],  #483 (line in Coconut source)
    patterns: _coconut.typing.Sequence[RedisPChannel]  #484 (line in Coconut source)
    ) -> IO[Unit]:  #485 (line in Coconut source)
    """
    removeChannels :: MonadIO m => PubSubController -> [RedisChannel] -> [RedisPChannel] -> m ()
    -- unsubscribes from channels, removing all of their callbacks
    """  #489 (line in Coconut source)
    if channels or patterns:  #492 (line in Coconut source)
        return _coconut_tail_call_of(void)(atomically(_remove(ctrl, channels, patterns)))  #491 (line in Coconut source)
    return _NOTHING  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeChannels)  #481 (line in Coconut source)


@do  #497 (line in Coconut source)
async def removeChannelsAndWait(  #498 (line in Coconut source)
    ctrl: PubSubController,  #499 (line in Coconut source)
    channels: _coconut.typing.Sequence[RedisChannel],  #500 (line in Coconut source)
    patterns: _coconut.typing.Sequence[RedisPChannel]  #501 (line in Coconut source)
    ) -> IO[Unit]:  #502 (line in Coconut source)
    """
    removeChannelsAndWait :: MonadIO m => PubSubController -> [RedisChannel] -> [RedisPChannel] -> m ()
    -- removeChannels, waiting until Redis has confirmed it
    """  #506 (line in Coconut source)
    old, old_patterns = await atomically(_remove(ctrl, channels, patterns))  #507 (line in Coconut source)
    return atomically(  #508 (line in Coconut source)
        (seqM)(_waiting_for(ctrl.  #510 (line in Coconut source)
        channels.toRemove, old),  #509 (line in Coconut source)
        _waiting_for(ctrl.patterns.toRemove, old_patterns)))  #510 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeChannelsAndWait)  #497 (line in Coconut source)


@do  #514 (line in Coconut source)
async def _unregister_from(  #515 (line in Coconut source)
    data_: _ChannelData,  #516 (line in Coconut source)
    channels: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, T.Any])],  #517 (line in Coconut source)
    ident_: int  #518 (line in Coconut source)
    ) -> STM[T.List[bytes]]:  #519 (line in Coconut source)
    """Remove the callbacks that were registered together, resulting in the channels that have none now."""  #520 (line in Coconut source)
    callbacks = await readTVar(data_.subscribed)  #521 (line in Coconut source)
    names = [  #522 (line in Coconut source)
        name for name in _encoded((name for name, _ in channels)) if name in callbacks]  #523 (line in Coconut source)
    left = {  #525 (line in Coconut source)
        name: tuple((entry for entry in callbacks[name] if entry[0] != ident_))  #526 (line in Coconut source)
        for name in names}  #527 (line in Coconut source)
    empty = [name for name, funcs in left.items() if not funcs]  #529 (line in Coconut source)
    await writeTVar(data_.subscribed, _without({**callbacks, **left}, empty))  #530 (line in Coconut source)
    await modifyTVar_(data_.toSubscribe, _coconut.operator.methodcaller("difference", empty))  #531 (line in Coconut source)
    return pure(empty)  #532 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unregister_from)  #514 (line in Coconut source)


@do  #535 (line in Coconut source)
async def _unregister(  #536 (line in Coconut source)
    ctrl: PubSubController,  #537 (line in Coconut source)
    channels: T.Any,  #538 (line in Coconut source)
    patterns: T.Any,  #539 (line in Coconut source)
    ident_: int  #540 (line in Coconut source)
    ) -> STM[Unit]:  #541 (line in Coconut source)
    empty = await _unregister_from(ctrl.channels, channels, ident_)  #542 (line in Coconut source)
    empty_patterns = await _unregister_from(ctrl.patterns, patterns, ident_)  #543 (line in Coconut source)
    return writeTBQueue(ctrl.changes, _dropped(empty, empty_patterns))  #544 (line in Coconut source)


# (from the thread that receives messages)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unregister)  #535 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def _call_all(conn: _PP.Connection, message: Message, callbacks: T.Any) -> IO[T.Any]:  #550 (line in Coconut source)
    return _coconut_tail_call_of(conn.hooks.callbackHook(  #551 (line in Coconut source)
        lambda msg: (fmap)(const(PubSub()), mapM_((lambda entry: entry[1](msg)), callbacks)))  #552 (line in Coconut source)
        )(message)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_all)  #550 (line in Coconut source)


if TYPE_CHECKING:  #556 (line in Coconut source)
    @_coconut_tco  #556 (line in Coconut source)
    def _dispatched(ctrl: PubSubController, conn: _PP.Connection, reply: _PubSubReply) -> IO[T.Any]:  #556 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #556 (line in Coconut source)
            if _coconut.isinstance(reply, _Msg) or _coconut.isinstance(reply, _Subscribed) or _coconut.isinstance(reply, _PSubscribed) or _coconut.isinstance(reply, _Unsubscribed) or _coconut.isinstance(reply, _PUnsubscribed):  #556 (line in Coconut source)
                pass  #556 (line in Coconut source)
            else:  #556 (line in Coconut source)
                _coconut.match_must_be_total(reply)  #556 (line in Coconut source)
        if _coconut.isinstance(reply, _Msg):  #558 (line in Coconut source)
            message = reply.message  #558 (line in Coconut source)
            data_, _coconut_case_name_0, args = (  #559 (line in Coconut source)
                (ctrl.channels, message.msgChannel, ())  #560 (line in Coconut source)
                if (isinstance)(message, ChannelMessage)  #561 (line in Coconut source)
                else (ctrl.patterns, message.msgPattern, (message.msgChannel,)))  #562 (line in Coconut source)
            def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #564 (line in Coconut source)
                if TYPE_CHECKING:  #564 (line in Coconut source)
                    callbacks = func = ident_ = _coconut.typing.cast(_coconut.typing.Any, None)  #564 (line in Coconut source)
                else:  #564 (line in Coconut source)
                    try: callbacks = _coconut_lambda_locals_0['callbacks'] if 'callbacks' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #564 (line in Coconut source)
                    except _coconut.NameError: pass  #564 (line in Coconut source)
                    try: func = _coconut_lambda_locals_0['func'] if 'func' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #564 (line in Coconut source)
                    except _coconut.NameError: pass  #564 (line in Coconut source)
                    try: ident_ = _coconut_lambda_locals_0['ident_'] if 'ident_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #564 (line in Coconut source)
                    except _coconut.NameError: pass  #564 (line in Coconut source)
                @_coconut_tco  #564 (line in Coconut source)
                def _coconut_lambda_1(msg):  #568 (line in Coconut source)
                    return _coconut_tail_call_of(func)(*args, msg.msgMessage)  #568 (line in Coconut source)

                return _coconut_lambda_1  #568 (line in Coconut source)
            return (bind)(readTVarIO(data_.subscribed), (lambda callbacks: _call_all(  #564 (line in Coconut source)
                conn,  #565 (line in Coconut source)
                message, [  #566 (line in Coconut source)
                    (ident_, _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: callbacks, lambda: func, lambda: ident_, ))))  #568 (line in Coconut source)
                    for ident_, func in callbacks.get(_coconut_case_name_0, ())])))  #569 (line in Coconut source)
        if _coconut.isinstance(reply, _Subscribed):  #572 (line in Coconut source)
            _coconut_case_name_1 = reply.channel  #572 (line in Coconut source)
            return _confirmed(ctrl.channels.toSubscribe, _coconut_case_name_1)  #572 (line in Coconut source)
        if _coconut.isinstance(reply, _PSubscribed):  #573 (line in Coconut source)
            _coconut_case_name_2 = reply.pattern  #573 (line in Coconut source)
            return _confirmed(ctrl.patterns.toSubscribe, _coconut_case_name_2)  #573 (line in Coconut source)
        if _coconut.isinstance(reply, _Unsubscribed):  #574 (line in Coconut source)
            _coconut_case_name_3 = reply.channel  #574 (line in Coconut source)
            return _confirmed(ctrl.channels.toRemove, _coconut_case_name_3)  #574 (line in Coconut source)
        if _coconut.isinstance(reply, _PUnsubscribed):  #575 (line in Coconut source)
            _coconut_case_name_4 = reply.pattern  #575 (line in Coconut source)
            return _confirmed(ctrl.patterns.toRemove, _coconut_case_name_4)  #575 (line in Coconut source)


        raise _coconut.NotImplementedError  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    @_coconut_tco  #556 (line in Coconut source)
    @_coconut_match_params('3 ctrl, conn, reply', {"ctrl": 'PubSubController', "conn": '_PP.Connection', "reply": '_PubSubReply', "return": 'IO[T.Any]'})  #556 (line in Coconut source)
    def _dispatched(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #556 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #556 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #556 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #556 (line in Coconut source)
        if not _coconut_match_check_0:  #558 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctrl" not in _coconut_match_kwargs) and ("conn" not in _coconut_match_kwargs):  #558 (line in Coconut source)
                _coconut_match_set_name_ctrl = _coconut_match_args[0]  #558 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[1]  #558 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #558 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _Msg):  #558 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Msg and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, _Msg, '_Msg', 1)  #558 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #558 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_12[0]  #558 (line in Coconut source)
                        if not _coconut_match_kwargs:  #558 (line in Coconut source)
                            _coconut_match_check_0 = True  #558 (line in Coconut source)
            if _coconut_match_check_0:  #558 (line in Coconut source)
                ctrl = _coconut_match_set_name_ctrl  #558 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #558 (line in Coconut source)
                message = _coconut_match_set_name_message  #558 (line in Coconut source)

                data_, name, args = (  #559 (line in Coconut source)
                    (ctrl.channels, message.msgChannel, ())  #560 (line in Coconut source)
                    if (isinstance)(message, ChannelMessage)  #561 (line in Coconut source)
                    else (ctrl.patterns, message.msgPattern, (message.msgChannel,)))  #562 (line in Coconut source)
                def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #564 (line in Coconut source)
                    if TYPE_CHECKING:  #564 (line in Coconut source)
                        callbacks = func = ident_ = _coconut.typing.cast(_coconut.typing.Any, None)  #564 (line in Coconut source)
                    else:  #564 (line in Coconut source)
                        try: callbacks = _coconut_lambda_locals_0['callbacks'] if 'callbacks' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #564 (line in Coconut source)
                        except _coconut.NameError: pass  #564 (line in Coconut source)
                        try: func = _coconut_lambda_locals_0['func'] if 'func' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #564 (line in Coconut source)
                        except _coconut.NameError: pass  #564 (line in Coconut source)
                        try: ident_ = _coconut_lambda_locals_0['ident_'] if 'ident_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #564 (line in Coconut source)
                        except _coconut.NameError: pass  #564 (line in Coconut source)
                    @_coconut_tco  #564 (line in Coconut source)
                    def _coconut_lambda_1(msg):  #568 (line in Coconut source)
                        return _coconut_tail_call_of(func)(*args, msg.msgMessage)  #568 (line in Coconut source)

                    return _coconut_lambda_1  #568 (line in Coconut source)
                return _coconut_tail_call_of((bind))(readTVarIO(data_.subscribed), (lambda callbacks: _call_all(  #564 (line in Coconut source)
                    conn,  #565 (line in Coconut source)
                    message, [  #566 (line in Coconut source)
                        (ident_, _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: callbacks, lambda: func, lambda: ident_, ))))  #568 (line in Coconut source)
                        for ident_, func in callbacks.get(name, ())])))  #569 (line in Coconut source)

        if not _coconut_match_check_0:  #572 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctrl" not in _coconut_match_kwargs):  #572 (line in Coconut source)
                _coconut_match_set_name_ctrl = _coconut_match_args[0]  #572 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #572 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, _Subscribed):  #572 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Subscribed and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, _Subscribed, '_Subscribed', 1)  #572 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #572 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_14[0]  #572 (line in Coconut source)
                        if not _coconut_match_kwargs:  #572 (line in Coconut source)
                            _coconut_match_check_0 = True  #572 (line in Coconut source)
            if _coconut_match_check_0:  #572 (line in Coconut source)
                ctrl = _coconut_match_set_name_ctrl  #572 (line in Coconut source)
                name = _coconut_match_set_name_name  #572 (line in Coconut source)

                return _coconut_tail_call_of(_confirmed)(ctrl.channels.toSubscribe, name)  #572 (line in Coconut source)

        if not _coconut_match_check_0:  #573 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctrl" not in _coconut_match_kwargs):  #573 (line in Coconut source)
                _coconut_match_set_name_ctrl = _coconut_match_args[0]  #573 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #573 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _PSubscribed):  #573 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _PSubscribed and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _PSubscribed, '_PSubscribed', 1)  #573 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #573 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_16[0]  #573 (line in Coconut source)
                        if not _coconut_match_kwargs:  #573 (line in Coconut source)
                            _coconut_match_check_0 = True  #573 (line in Coconut source)
            if _coconut_match_check_0:  #573 (line in Coconut source)
                ctrl = _coconut_match_set_name_ctrl  #573 (line in Coconut source)
                name = _coconut_match_set_name_name  #573 (line in Coconut source)

                return _coconut_tail_call_of(_confirmed)(ctrl.patterns.toSubscribe, name)  #573 (line in Coconut source)

        if not _coconut_match_check_0:  #574 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctrl" not in _coconut_match_kwargs):  #574 (line in Coconut source)
                _coconut_match_set_name_ctrl = _coconut_match_args[0]  #574 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #574 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, _Unsubscribed):  #574 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Unsubscribed and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, _Unsubscribed, '_Unsubscribed', 2)  #574 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #574 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_18[0]  #574 (line in Coconut source)
                        if not _coconut_match_kwargs:  #574 (line in Coconut source)
                            _coconut_match_check_0 = True  #574 (line in Coconut source)
            if _coconut_match_check_0:  #574 (line in Coconut source)
                ctrl = _coconut_match_set_name_ctrl  #574 (line in Coconut source)
                name = _coconut_match_set_name_name  #574 (line in Coconut source)

                return _coconut_tail_call_of(_confirmed)(ctrl.channels.toRemove, name)  #574 (line in Coconut source)

        if not _coconut_match_check_0:  #575 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctrl" not in _coconut_match_kwargs):  #575 (line in Coconut source)
                _coconut_match_set_name_ctrl = _coconut_match_args[0]  #575 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #575 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, _PUnsubscribed):  #575 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _PUnsubscribed and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, _PUnsubscribed, '_PUnsubscribed', 2)  #575 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #575 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20[0]  #575 (line in Coconut source)
                        if not _coconut_match_kwargs:  #575 (line in Coconut source)
                            _coconut_match_check_0 = True  #575 (line in Coconut source)
            if _coconut_match_check_0:  #575 (line in Coconut source)
                ctrl = _coconut_match_set_name_ctrl  #575 (line in Coconut source)
                name = _coconut_match_set_name_name  #575 (line in Coconut source)

                return _coconut_tail_call_of(_confirmed)(ctrl.patterns.toRemove, name)  #575 (line in Coconut source)



        if _coconut_match_check_0 is False:  #556 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dispatched', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)




@_coconut_tco  #578 (line in Coconut source)
def _confirmed(var: TVar[frozenset[bytes]], name: bytes) -> IO[Unit]:  #578 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(modifyTVar_(var, _coconut.operator.methodcaller("difference", [name,])))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_confirmed)  #578 (line in Coconut source)


@do  #582 (line in Coconut source)
async def _start_over(ctrl: PubSubController) -> STM[Unit]:  #583 (line in Coconut source)
    """Subscribe to everything, on a new connection."""  #584 (line in Coconut source)
    await flushTBQueue(ctrl.changes)  #585 (line in Coconut source)
    channels = await readTVar(ctrl.channels.subscribed)  #586 (line in Coconut source)
    patterns = await readTVar(ctrl.patterns.subscribed)  #587 (line in Coconut source)
    await writeTBQueue(  #588 (line in Coconut source)
        ctrl.changes, (mappend)(subscribe(list(channels)), psubscribe(list(patterns))))  #589 (line in Coconut source)
    await writeTVar(ctrl.channels.toSubscribe, frozenset(channels))  #591 (line in Coconut source)
    return writeTVar(ctrl.patterns.toSubscribe, frozenset(patterns))  #592 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_over)  #582 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def pubSubForever(  #595 (line in Coconut source)
    conn: Connection,  #596 (line in Coconut source)
    ctrl: PubSubController,  #597 (line in Coconut source)
    onInitialLoad: IO[T.Any]  #598 (line in Coconut source)
    ) -> IO[Unit]:  #599 (line in Coconut source)
    """
    pubSubForever :: Connection -> PubSubController -> IO () -> IO ()
    -- calls the controller's callbacks for messages, and runs an action when
    --  Redis has confirmed all of its first subscriptions. It only ends with an
    --  exception, such as when the connection is lost, after which it can be
    --  started again: the controller still knows all of the subscriptions
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(withRawConnection)(conn, lambda raw: _forever(raw, ctrl, onInitialLoad))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pubSubForever)  #595 (line in Coconut source)


@do  #610 (line in Coconut source)
async def _forever(  #611 (line in Coconut source)
    conn: _PP.Connection,  #612 (line in Coconut source)
    ctrl: PubSubController,  #613 (line in Coconut source)
    onInitialLoad: IO[T.Any]  #614 (line in Coconut source)
    ) -> IO[Unit]:  #615 (line in Coconut source)
    await atomically(_start_over(ctrl))  #616 (line in Coconut source)
    listening = forever((bind)(fmap(_decodeMsg, _PP.recv(conn)), _coconut_partial(_dispatched, ctrl, conn)))  #617 (line in Coconut source)
    sending = forever((bind)(atomically(readTBQueue(ctrl.changes)), _coconut_partial(_change, conn)))  #618 (line in Coconut source)
    return withAsync(  #619 (line in Coconut source)
        listening,  #620 (line in Coconut source)
        lambda listener: withAsync(  #621 (line in Coconut source)
            sending, lambda sender: _supervised(ctrl, listener, sender, onInitialLoad)))  #622 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forever)  #610 (line in Coconut source)


@do  #627 (line in Coconut source)
async def _supervised(  #628 (line in Coconut source)
    ctrl: PubSubController,  #629 (line in Coconut source)
    listener: T.Any,  #630 (line in Coconut source)
    sender: T.Any,  #631 (line in Coconut source)
    onInitialLoad: IO[T.Any]  #632 (line in Coconut source)
    ) -> IO[Unit]:  #633 (line in Coconut source)
    loaded = (  #634 (line in Coconut source)
        (seqM)(_waiting_all(ctrl.  #636 (line in Coconut source)
        channels.toSubscribe),  #635 (line in Coconut source)
        _waiting_all(ctrl.patterns.toSubscribe)))  #636 (line in Coconut source)
    first = await atomically((  #638 (line in Coconut source)
        orElse)(  #640 (line in Coconut source)
        ((fmap)(Left, waitEitherCatchSTM(listener, sender))),  #639 (line in Coconut source)
        ((fmap)(Right, loaded))))  #640 (line in Coconut source)
    # (if one of them failed, that's what this waits for next)
    await (void(onInitialLoad) if (isinstance)(first, Right) else _NOTHING)  #643 (line in Coconut source)
    ended = await waitEitherCatch(listener, sender)  #644 (line in Coconut source)
    return either(throwIO, const(_NOTHING), ended[0])  #645 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_supervised)  #627 (line in Coconut source)


@_coconut_tco  #648 (line in Coconut source)
def _waiting_all(var: TVar[frozenset[bytes]]) -> STM[Unit]:  #648 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(var), (lambda left: retry if left else pure(())))  #649 (line in Coconut source)


# One connection for one function:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_waiting_all)  #648 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #655 (line in Coconut source)

@_coconut_tco  #665 (line in Coconut source)
def withPubSub(  #655 (line in Coconut source)
    conn: Connection,  #656 (line in Coconut source)
    channels: _coconut.typing.Sequence[ByteString],  #657 (line in Coconut source)
    patterns: _coconut.typing.Sequence[ByteString],  #658 (line in Coconut source)
    action: _coconut.typing.Callable[[STM[Message]], IO[_coconut_typevar_R_0]]  #659 (line in Coconut source)
    ) -> IO[_coconut_typevar_R_0]:  #660 (line in Coconut source)
    """
    withPubSub :: Connection -> [ByteString] -> [ByteString] -> (STM Message -> IO r) -> IO r
    -- subscribes to channels and patterns while a function runs, that's given
    --  what waits for the next message
    """  #665 (line in Coconut source)
    return _coconut_tail_call_of(withRawConnection)(conn, lambda raw: _with_messages(raw, channels, patterns, action))  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPubSub)  #655 (line in Coconut source)


@do  #669 (line in Coconut source)
async def _with_messages(  #670 (line in Coconut source)
    conn: _PP.Connection,  #671 (line in Coconut source)
    channels: _coconut.typing.Sequence[ByteString],  #672 (line in Coconut source)
    patterns: _coconut.typing.Sequence[ByteString],  #673 (line in Coconut source)
    action: T.Any  #674 (line in Coconut source)
    ) -> IO[T.Any]:  #675 (line in Coconut source)
    messages = await newTQueueIO  #676 (line in Coconut source)
    await _change(conn, (mappend)(subscribe(channels), psubscribe(patterns)))  #677 (line in Coconut source)
    done = _change(conn, _dropped(_encoded(channels), _encoded(patterns)))  #678 (line in Coconut source)
    _, result = await concurrently(  #679 (line in Coconut source)
        _queueing(conn, messages) if channels or patterns else _NOTHING,  #680 (line in Coconut source)
        (finally_)(action(readTQueue(messages)), done))  #681 (line in Coconut source)
    return pure(result)  #683 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_messages)  #669 (line in Coconut source)


@do  #686 (line in Coconut source)
async def _queueing(conn: _PP.Connection, messages: T.Any) -> IO[Unit]:  #687 (line in Coconut source)
    _coconut_case_match_to_2 = await fmap(_decodeMsg, _PP.recv(conn))  #688 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #689 (line in Coconut source)
    if TYPE_CHECKING:  #689 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #689 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #689 (line in Coconut source)
        message = _coconut_sentinel  #689 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, _Msg):  #689 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Msg and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Msg, '_Msg', 1)  #689 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #689 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_21[0]  #689 (line in Coconut source)
            _coconut_case_match_check_2 = True  #689 (line in Coconut source)
    if _coconut_case_match_check_2:  #689 (line in Coconut source)
        message = _coconut_match_set_name_message  #689 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #689 (line in Coconut source)
        await atomically(writeTQueue(messages, message))  #690 (line in Coconut source)
        return _queueing(conn, messages)  #691 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #692 (line in Coconut source)
        if TYPE_CHECKING:  #692 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #692 (line in Coconut source)
        _coconut_case_match_check_2 = True  #692 (line in Coconut source)
        if _coconut_case_match_check_2:  #692 (line in Coconut source)
            _coconut_case_match_check_2 = False  #692 (line in Coconut source)
            if not _coconut_case_match_check_2:  #692 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Unsubscribed):  #692 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Unsubscribed and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Unsubscribed, '_Unsubscribed', 2)  #692 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[1] == 0):  #692 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #692 (line in Coconut source)

            if not _coconut_case_match_check_2:  #692 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _PUnsubscribed):  #692 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _PUnsubscribed and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _PUnsubscribed, '_PUnsubscribed', 2)  #692 (line in Coconut source)
                    if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_23[1] == 0):  #692 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #692 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #692 (line in Coconut source)
            return pure(())  #693 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #694 (line in Coconut source)
        return _queueing(conn, messages)  #695 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_queueing)  #686 (line in Coconut source)


__all__ = [  #698 (line in Coconut source)
    "PubSub", "subscribe", "unsubscribe", "psubscribe", "punsubscribe", "Message",  #699 (line in Coconut source)
    "ChannelMessage", "PMessage", "publish", "pubSub", "RedisChannel", "RedisPChannel",  #700 (line in Coconut source)
    "MessageCallback",  #701 (line in Coconut source)
    "PMessageCallback",  #702 (line in Coconut source)
    "UnregisterCallbacksAction",  #703 (line in Coconut source)
    "PubSubController",  #704 (line in Coconut source)
    "newPubSubController", "currentChannels", "currentPChannels", "pendingChannels",  #705 (line in Coconut source)
    "pendingPatternChannels", "addChannels", "addChannelsAndWait", "removeChannels",  #706 (line in Coconut source)
    "removeChannelsAndWait", "pubSubForever", "withPubSub"]  #707 (line in Coconut source)
