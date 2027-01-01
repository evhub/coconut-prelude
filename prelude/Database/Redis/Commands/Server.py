#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf6aafaae

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Server.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Server: the server's settings, clients, and state.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #9 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #9 (line in Coconut source)
from prelude.Database.Redis.Protocol import MultiBulk  #10 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #10 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #11 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #11 (line in Coconut source)
from prelude.Database.Redis.Types import option  #11 (line in Coconut source)
from prelude.Database.Redis.Types import record  #11 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #11 (line in Coconut source)


#: bgrewriteaof :: RedisCtx m f => m (f Status)
#:  -- asynchronously rewrite the append-only file
bgrewriteaof: Returning[Status] = sendRequest(Status, ["BGREWRITEAOF",])  #16 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)


#: save :: RedisCtx m f => m (f Status)
#:  -- synchronously save the dataset to disk
save: Returning[Status] = sendRequest(Status, ["SAVE",])  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)


#: bgsave :: RedisCtx m f => m (f Status)
#:  -- asynchronously save the dataset to disk
bgsave: Returning[Status] = sendRequest(Status, ["BGSAVE",])  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)


#: bgsaveSchedule :: RedisCtx m f => m (f Status)
#:  -- asynchronously save the dataset to disk
bgsaveSchedule: Returning[Status] = sendRequest(Status, ["BGSAVE", "SCHEDULE"])  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)


#: clientGetname :: RedisCtx m f => m (f (Maybe ByteString))
#:  -- get the current connection name
clientGetname: Returning[Maybe[bytes]] = sendRequest(Maybe[bytes], ["CLIENT", "GETNAME"])  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


#: clientId :: RedisCtx m f => m (f Integer)
#:  -- get the current connection ID
clientId: Returning[int] = sendRequest(int, ["CLIENT", "ID"])  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


#: clientList :: RedisCtx m f => m (f [ByteString])
#:  -- get the list of client connections
_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #46 (line in Coconut source)
clientList: Returning[_coconut.typing.Sequence[bytes]] = sendRequest(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_0], ["CLIENT", "LIST"])  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def clientPause(timeout: int) -> Returning[Status]:  #49 (line in Coconut source)
    """
    clientPause :: RedisCtx m f => Integer -> m (f Status)
    -- stop processing commands from clients for some time
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLIENT", "PAUSE", timeout])  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clientPause)  #49 (line in Coconut source)


class _coconut_union_ReplyMode(_coconut.union_base):  #57 (line in Coconut source)
    """
    data ReplyMode = On | Off | Skip
    """  #60 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[On], _coconut.typing.Type[Off], _coconut.typing.Type[Skip]], ...]]'  #57 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ReplyMode]]'  #57 (line in Coconut source)
    else:  #57 (line in Coconut source)
        _coconut_union_variants = ('On', 'Off', 'Skip')  #57 (line in Coconut source)

    if TYPE_CHECKING:  #66 (line in Coconut source)
        def __encode__(self: ReplyMode) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #66 (line in Coconut source)
                if _coconut.isinstance(self, On) or _coconut.isinstance(self, Off) or _coconut.isinstance(self, Skip):  #66 (line in Coconut source)
                    pass  #66 (line in Coconut source)
                else:  #66 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #66 (line in Coconut source)
            if _coconut.isinstance(self, On):  #68 (line in Coconut source)
                return b"ON"  #68 (line in Coconut source)
            if _coconut.isinstance(self, Off):  #69 (line in Coconut source)
                return b"OFF"  #69 (line in Coconut source)
            if _coconut.isinstance(self, Skip):  #70 (line in Coconut source)
                return b"SKIP"  #70 (line in Coconut source)


            raise _coconut.NotImplementedError  #66 (line in Coconut source)
    else:  #66 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #66 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #66 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #66 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
            if not _coconut_match_check_0:  #68 (line in Coconut source)
                if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #68 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, On):  #68 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is On and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, On, 'On', 0)  #68 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #68 (line in Coconut source)
                            if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)

                    return b"ON"  #68 (line in Coconut source)

            if not _coconut_match_check_0:  #69 (line in Coconut source)
                if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #69 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Off):  #69 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Off and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Off, 'Off', 0)  #69 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #69 (line in Coconut source)
                            if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)

                    return b"OFF"  #69 (line in Coconut source)

            if not _coconut_match_check_0:  #70 (line in Coconut source)
                if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #70 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Skip):  #70 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Skip and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, Skip, 'Skip', 0)  #70 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #70 (line in Coconut source)
                            if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)

                    return b"SKIP"  #70 (line in Coconut source)



            if _coconut_match_check_0 is False:  #66 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #57 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ReplyMode = _coconut.class_named(_coconut_py_str('ReplyMode'))(_coconut_union_ReplyMode)  #57 (line in Coconut source)
class On(_coconut_union_ReplyMode, _coconut.collections.namedtuple("On", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

class Off(_coconut_union_ReplyMode, _coconut.collections.namedtuple("Off", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

class Skip(_coconut_union_ReplyMode, _coconut.collections.namedtuple("Skip", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    ReplyMode: _coconut.typing.TypeAlias = On | Off | Skip  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _coconut_union_ReplyMode.__union_variants__ = (On, Off, Skip)  #57 (line in Coconut source)
    _coconut_union_ReplyMode.__union__ = _coconut_union_ReplyMode  #57 (line in Coconut source)
    ReplyMode = _coconut_union_ReplyMode  #57 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def clientReply(mode: ReplyMode) -> Returning[bool]:  #73 (line in Coconut source)
    """
    clientReply :: RedisCtx m f => ReplyMode -> m (f Bool)
    -- instruct the server whether to reply to commands
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["CLIENT REPLY", mode])  #78 (line in Coconut source)


#: clientUnpause :: RedisCtx m f => m (f Status)
#:  -- resumes processing commands from paused clients
if not TYPE_CHECKING: _coconut_lazy_annotate_def(clientReply)  #73 (line in Coconut source)


clientUnpause: Returning[Status] = sendRequest(Status, ["CLIENT", "UNPAUSE"])  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def clientSetname(connectionName: ByteString) -> Returning[Status]:  #86 (line in Coconut source)
    """
    clientSetname :: RedisCtx m f => ByteString -> m (f Status)
    -- set the current connection name
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLIENT", "SETNAME", connectionName])  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clientSetname)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def clientNoTouch(on: bool) -> Returning[Status]:  #94 (line in Coconut source)
    """
    clientNoTouch :: RedisCtx m f => Bool -> m (f Status)
    -- controls whether commands sent by the client affect the LRU/LFU of accessed keys
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLIENT", "NO-TOUCH", "ON" if on else "OFF"])  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clientNoTouch)  #94 (line in Coconut source)


class _coconut_union_ClientSetInfoOpts(_coconut.union_base):  #102 (line in Coconut source)
    """
    data ClientSetInfoOpts = ClientSetInfoLibName ByteString | ClientSetInfoLibVer
        ByteString
    """  #106 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ClientSetInfoLibName], _coconut.typing.Type[ClientSetInfoLibVer]], ...]]'  #102 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClientSetInfoOpts]]'  #102 (line in Coconut source)
    else:  #102 (line in Coconut source)
        _coconut_union_variants = ('ClientSetInfoLibName', 'ClientSetInfoLibVer')  #102 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ClientSetInfoOpts = _coconut.class_named(_coconut_py_str('ClientSetInfoOpts'))(_coconut_union_ClientSetInfoOpts)  #102 (line in Coconut source)
class ClientSetInfoLibName(_coconut_union_ClientSetInfoOpts, _coconut.NamedTuple("ClientSetInfoLibName", [("x", 'ByteString')]), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('x',)  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        x: ByteString  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #107 (line in Coconut source)
class ClientSetInfoLibVer(_coconut_union_ClientSetInfoOpts, _coconut.NamedTuple("ClientSetInfoLibVer", [("x", 'ByteString')]), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('x',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        x: ByteString  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #108 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    ClientSetInfoOpts: _coconut.typing.TypeAlias = ClientSetInfoLibName | ClientSetInfoLibVer  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    _coconut_union_ClientSetInfoOpts.__union_variants__ = (ClientSetInfoLibName, ClientSetInfoLibVer)  #102 (line in Coconut source)
    _coconut_union_ClientSetInfoOpts.__union__ = _coconut_union_ClientSetInfoOpts  #102 (line in Coconut source)
    ClientSetInfoOpts = _coconut_union_ClientSetInfoOpts  #102 (line in Coconut source)

if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def clientSetinfo(info: ClientSetInfoOpts) -> Returning[Status]:  #111 (line in Coconut source)
        """
    clientSetinfo :: RedisCtx m f => ClientSetInfoOpts -> m (f Status)
    -- sets information about the client's library, that CLIENT LIST shows
    """  #111 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #111 (line in Coconut source)
            if _coconut.isinstance(info, ClientSetInfoLibName) or _coconut.isinstance(info, ClientSetInfoLibVer):  #111 (line in Coconut source)
                pass  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(info)  #111 (line in Coconut source)
        if _coconut.isinstance(info, ClientSetInfoLibName):  #117 (line in Coconut source)
            name = info.x  #117 (line in Coconut source)
            return sendRequest(Status, ["CLIENT", "SETINFO", "LIB-NAME", name])  #118 (line in Coconut source)
        if _coconut.isinstance(info, ClientSetInfoLibVer):  #119 (line in Coconut source)
            version = info.x  #119 (line in Coconut source)
            return sendRequest(Status, ["CLIENT", "SETINFO", "LIB-VER", version])  #120 (line in Coconut source)


        #: commandCount :: RedisCtx m f => m (f Integer)
        #:  -- get total number of Redis commands
        raise _coconut.NotImplementedError  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 info', {"info": 'ClientSetInfoOpts', "return": 'Returning[Status]'})  #111 (line in Coconut source)
    def clientSetinfo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """
    clientSetinfo :: RedisCtx m f => ClientSetInfoOpts -> m (f Status)
    -- sets information about the client's library, that CLIENT LIST shows
    """  #111 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not _coconut_match_check_1:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ClientSetInfoLibName):  #117 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ClientSetInfoLibName and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, ClientSetInfoLibName, 'ClientSetInfoLibName', 1)  #117 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                name = _coconut_match_set_name_name  #117 (line in Coconut source)

                return _coconut_tail_call_of(sendRequest)(Status, ["CLIENT", "SETINFO", "LIB-NAME", name])  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ClientSetInfoLibVer):  #119 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ClientSetInfoLibVer and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ClientSetInfoLibVer, 'ClientSetInfoLibVer', 1)  #119 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_9[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                version = _coconut_match_set_name_version  #119 (line in Coconut source)

                return _coconut_tail_call_of(sendRequest)(Status, ["CLIENT", "SETINFO", "LIB-VER", version])  #120 (line in Coconut source)





        if _coconut_match_check_1 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def clientSetinfo', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




commandCount: Returning[int] = sendRequest(int, ["COMMAND", "COUNT"])  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def commandInfo(commandName: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bytes]]:  #128 (line in Coconut source)
    """
    commandInfo :: RedisCtx m f => [ByteString] -> m (f [ByteString])
    -- get array of specific Redis command details
    """  #132 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #133 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_1], ["COMMAND", "INFO", *commandName])  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandInfo)  #128 (line in Coconut source)


class _coconut_union_CommandListFilter(_coconut.union_base):  #136 (line in Coconut source)
    """
    data CommandListFilter = CommandListFilterByModule ByteString |
        CommandListFilterByAclCat ByteString | CommandListFilterByPattern
        ByteString
    """  #141 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CommandListFilterByModule], _coconut.typing.Type[CommandListFilterByAclCat], _coconut.typing.Type[CommandListFilterByPattern]], ...]]'  #136 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CommandListFilter]]'  #136 (line in Coconut source)
    else:  #136 (line in Coconut source)
        _coconut_union_variants = ('CommandListFilterByModule', 'CommandListFilterByAclCat', 'CommandListFilterByPattern')  #136 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CommandListFilter = _coconut.class_named(_coconut_py_str('CommandListFilter'))(_coconut_union_CommandListFilter)  #136 (line in Coconut source)
class CommandListFilterByModule(_coconut_union_CommandListFilter, _coconut.NamedTuple("CommandListFilterByModule", [("x", 'ByteString')]), _coconut.union_variant):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('x',)  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        x: ByteString  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #142 (line in Coconut source)
class CommandListFilterByAclCat(_coconut_union_CommandListFilter, _coconut.NamedTuple("CommandListFilterByAclCat", [("x", 'ByteString')]), _coconut.union_variant):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('x',)  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        x: ByteString  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #143 (line in Coconut source)
class CommandListFilterByPattern(_coconut_union_CommandListFilter, _coconut.NamedTuple("CommandListFilterByPattern", [("x", 'ByteString')]), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('x',)  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        x: ByteString  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #144 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    CommandListFilter: _coconut.typing.TypeAlias = CommandListFilterByModule | CommandListFilterByAclCat | CommandListFilterByPattern  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    _coconut_union_CommandListFilter.__union_variants__ = (CommandListFilterByModule, CommandListFilterByAclCat, CommandListFilterByPattern)  #136 (line in Coconut source)
    _coconut_union_CommandListFilter.__union__ = _coconut_union_CommandListFilter  #136 (line in Coconut source)
    CommandListFilter = _coconut_union_CommandListFilter  #136 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def commandListOpts(command_filter: Maybe[CommandListFilter]) -> Returning[_coconut.typing.Sequence[bytes]]:  #147 (line in Coconut source)
    """
    commandListOpts :: RedisCtx m f => Maybe CommandListFilter -> m (f [ByteString])
    -- returns a list of command names
    """  #151 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #152 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_2],  #152 (line in Coconut source)
        ["COMMAND", "LIST", *maybe([], commandFilterToArgs, command_filter)])  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandListOpts)  #147 (line in Coconut source)


if TYPE_CHECKING:  #158 (line in Coconut source)
    def commandFilterToArgs(command_filter: CommandListFilter) -> T.List[T.Any]:  #158 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #158 (line in Coconut source)
            if _coconut.isinstance(command_filter, CommandListFilterByModule) or _coconut.isinstance(command_filter, CommandListFilterByAclCat) or _coconut.isinstance(command_filter, CommandListFilterByPattern):  #158 (line in Coconut source)
                pass  #158 (line in Coconut source)
            else:  #158 (line in Coconut source)
                _coconut.match_must_be_total(command_filter)  #158 (line in Coconut source)
        if _coconut.isinstance(command_filter, CommandListFilterByModule):  #160 (line in Coconut source)
            name = command_filter.x  #160 (line in Coconut source)
            return ["FILTERBY", "MODULE", name]  #160 (line in Coconut source)
        if _coconut.isinstance(command_filter, CommandListFilterByAclCat):  #161 (line in Coconut source)
            category = command_filter.x  #161 (line in Coconut source)
            return ["FILTERBY", "ACLCAT", category]  #161 (line in Coconut source)
        if _coconut.isinstance(command_filter, CommandListFilterByPattern):  #162 (line in Coconut source)
            pattern = command_filter.x  #162 (line in Coconut source)
            return ["FILTERBY", "PATTERN", pattern]  #162 (line in Coconut source)


        #: commandList :: RedisCtx m f => m (f [ByteString])
        #:  -- returns a list of command names
        raise _coconut.NotImplementedError  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    @_coconut_match_params('1 command_filter', {"command_filter": 'CommandListFilter', "return": 'T.List[T.Any]'})  #158 (line in Coconut source)
    def commandFilterToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        if not _coconut_match_check_2:  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, CommandListFilterByModule):  #160 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is CommandListFilterByModule and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, CommandListFilterByModule, 'CommandListFilterByModule', 1)  #160 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                name = _coconut_match_set_name_name  #160 (line in Coconut source)

                return ["FILTERBY", "MODULE", name]  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, CommandListFilterByAclCat):  #161 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is CommandListFilterByAclCat and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, CommandListFilterByAclCat, 'CommandListFilterByAclCat', 1)  #161 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_category = _coconut_match_temp_13[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                category = _coconut_match_set_name_category  #161 (line in Coconut source)

                return ["FILTERBY", "ACLCAT", category]  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, CommandListFilterByPattern):  #162 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is CommandListFilterByPattern and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, CommandListFilterByPattern, 'CommandListFilterByPattern', 1)  #162 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_15[0]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #162 (line in Coconut source)

                return ["FILTERBY", "PATTERN", pattern]  #162 (line in Coconut source)





        if _coconut_match_check_2 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def commandFilterToArgs', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




commandList: Returning[_coconut.typing.Sequence[bytes]] = commandListOpts(nothing)  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


class _coconut_union_HotkeysMetric(_coconut.union_base):  #170 (line in Coconut source)
    """
    data HotkeysMetric = HotkeysMetricCPU | HotkeysMetricNET
    """  #173 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    if TYPE_CHECKING:  #170 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HotkeysMetricCPU], _coconut.typing.Type[HotkeysMetricNET]], ...]]'  #170 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HotkeysMetric]]'  #170 (line in Coconut source)
    else:  #170 (line in Coconut source)
        _coconut_union_variants = ('HotkeysMetricCPU', 'HotkeysMetricNET')  #170 (line in Coconut source)

    if TYPE_CHECKING:  #178 (line in Coconut source)
        def __encode__(self: HotkeysMetric) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #178 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #178 (line in Coconut source)
                if _coconut.isinstance(self, HotkeysMetricCPU) or _coconut.isinstance(self, HotkeysMetricNET):  #178 (line in Coconut source)
                    pass  #178 (line in Coconut source)
                else:  #178 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #178 (line in Coconut source)
            if _coconut.isinstance(self, HotkeysMetricCPU):  #180 (line in Coconut source)
                return b"CPU"  #180 (line in Coconut source)
            if _coconut.isinstance(self, HotkeysMetricNET):  #181 (line in Coconut source)
                return b"NET"  #181 (line in Coconut source)


            raise _coconut.NotImplementedError  #178 (line in Coconut source)
    else:  #178 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #178 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #178 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #178 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #178 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
            if not _coconut_match_check_3:  #180 (line in Coconut source)
                if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #180 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, HotkeysMetricCPU):  #180 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is HotkeysMetricCPU and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, HotkeysMetricCPU, 'HotkeysMetricCPU', 0)  #180 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_3 = True  #180 (line in Coconut source)
                if _coconut_match_check_3:  #180 (line in Coconut source)

                    return b"CPU"  #180 (line in Coconut source)

            if not _coconut_match_check_3:  #181 (line in Coconut source)
                if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #181 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, HotkeysMetricNET):  #181 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is HotkeysMetricNET and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, HotkeysMetricNET, 'HotkeysMetricNET', 0)  #181 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_3 = True  #181 (line in Coconut source)
                if _coconut_match_check_3:  #181 (line in Coconut source)

                    return b"NET"  #181 (line in Coconut source)



            if _coconut_match_check_3 is False:  #178 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #170 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HotkeysMetric = _coconut.class_named(_coconut_py_str('HotkeysMetric'))(_coconut_union_HotkeysMetric)  #170 (line in Coconut source)
class HotkeysMetricCPU(_coconut_union_HotkeysMetric, _coconut.collections.namedtuple("HotkeysMetricCPU", ()), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ()  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)

class HotkeysMetricNET(_coconut_union_HotkeysMetric, _coconut.collections.namedtuple("HotkeysMetricNET", ()), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ()  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    HotkeysMetric: _coconut.typing.TypeAlias = HotkeysMetricCPU | HotkeysMetricNET  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    _coconut_union_HotkeysMetric.__union_variants__ = (HotkeysMetricCPU, HotkeysMetricNET)  #170 (line in Coconut source)
    _coconut_union_HotkeysMetric.__union__ = _coconut_union_HotkeysMetric  #170 (line in Coconut source)
    HotkeysMetric = _coconut_union_HotkeysMetric  #170 (line in Coconut source)

class HotkeysStartOpts(_coconut.NamedTuple("HotkeysStartOpts", [("hotkeysStartTopKCount", 'Maybe[int]'), ("hotkeysStartDurationSeconds", 'Maybe[int]'), ("hotkeysStartSampleRatio", 'Maybe[int]'), ("hotkeysStartSlots", 'Maybe[_coconut.typing.Sequence[int]]')])):  #184 (line in Coconut source)
    """
    data HotkeysStartOpts = HotkeysStartOpts {..}
    """  #192 (line in Coconut source)


    #: defaultHotkeysStartOpts :: HotkeysStartOpts
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('hotkeysStartTopKCount', 'hotkeysStartDurationSeconds', 'hotkeysStartSampleRatio', 'hotkeysStartSlots')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        hotkeysStartTopKCount: Maybe[int]  #184 (line in Coconut source)
        hotkeysStartDurationSeconds: Maybe[int]  #184 (line in Coconut source)
        hotkeysStartSampleRatio: Maybe[int]  #184 (line in Coconut source)
        hotkeysStartSlots: Maybe[_coconut.typing.Sequence[int]]  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hotkeysStartTopKCount, hotkeysStartDurationSeconds, hotkeysStartSampleRatio, hotkeysStartSlots,) = _coconut.data_field_getters(4)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    def __new__(cls,  #184 (line in Coconut source)
        hotkeysStartTopKCount: Maybe[int]=nothing,  #185 (line in Coconut source)
        hotkeysStartDurationSeconds: Maybe[int]=nothing,  #186 (line in Coconut source)
        hotkeysStartSampleRatio: Maybe[int]=nothing,  #187 (line in Coconut source)
        hotkeysStartSlots: Maybe[_coconut.typing.Sequence[int]]=nothing):  #188 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (hotkeysStartTopKCount, hotkeysStartDurationSeconds, hotkeysStartSampleRatio, hotkeysStartSlots))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #184 (line in Coconut source)
        _field_defaults = {"hotkeysStartTopKCount": __new__.__defaults__[0], "hotkeysStartDurationSeconds": __new__.__defaults__[1], "hotkeysStartSampleRatio": __new__.__defaults__[2], "hotkeysStartSlots": __new__.__defaults__[3]}  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hotkeysStartTopKCount', 'hotkeysStartDurationSeconds', 'hotkeysStartSampleRatio', 'hotkeysStartSlots'))  #184 (line in Coconut source)

defaultHotkeysStartOpts: HotkeysStartOpts = HotkeysStartOpts()  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)


class HotkeysSlotRange(_coconut.NamedTuple("HotkeysSlotRange", [("hotkeysSlotRangeStart", 'int'), ("hotkeysSlotRangeEnd", 'int')])):  #199 (line in Coconut source)
    """
    data HotkeysSlotRange = HotkeysSlotRange {..}
    """  #202 (line in Coconut source)

    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('hotkeysSlotRangeStart', 'hotkeysSlotRangeEnd')  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        hotkeysSlotRangeStart: int  #199 (line in Coconut source)
        hotkeysSlotRangeEnd: int  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hotkeysSlotRangeStart, hotkeysSlotRangeEnd,) = _coconut.data_field_getters(2)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)

    @staticmethod  #204 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, HotkeysSlotRange]:  #205 (line in Coconut source)
        # (a slot on its own is a range of one)
        _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #207 (line in Coconut source)
        return _coconut_tail_call_of((bind))(decode(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_3], r), (lambda slots: (  #207 (line in Coconut source)
            Right(HotkeysSlotRange(slots[0], slots[-1]))  #208 (line in Coconut source)
            if len(slots) in (1, 2)  #209 (line in Coconut source)
            else Left(r))))  #210 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hotkeysSlotRangeStart', 'hotkeysSlotRangeEnd'))  #207 (line in Coconut source)

class HotkeysGetResponse(_coconut.NamedTuple("HotkeysGetResponse", [("hotkeysGetTrackingActive", 'bool'), ("hotkeysGetSampleRatio", 'int'), ("hotkeysGetSelectedSlots", '_coconut.typing.Sequence[HotkeysSlotRange]'), ("hotkeysGetAllCommandsAllSlotsUs", 'int'), ("hotkeysGetNetBytesAllCommandsAllSlots", 'int'), ("hotkeysGetCollectionStartTimeUnixMs", 'int'), ("hotkeysGetCollectionDurationMs", 'int'), ("hotkeysGetTotalCpuTimeUserMs", 'Maybe[int]'), ("hotkeysGetTotalCpuTimeSysMs", 'Maybe[int]'), ("hotkeysGetTotalNetBytes", 'Maybe[int]'), ("hotkeysGetByCpuTimeUs", 'Maybe[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, int])]]'), ("hotkeysGetByNetBytes", 'Maybe[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, int])]]'), ("hotkeysGetSampledCommandsSelectedSlotsUs", 'Maybe[int]'), ("hotkeysGetAllCommandsSelectedSlotsUs", 'Maybe[int]'), ("hotkeysGetNetBytesSampledCommandsSelectedSlots", 'Maybe[int]'), ("hotkeysGetNetBytesAllCommandsSelectedSlots", 'Maybe[int]')])):  #214 (line in Coconut source)
    """
    data HotkeysGetResponse = HotkeysGetResponse {..}
    """  #234 (line in Coconut source)

    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('hotkeysGetTrackingActive', 'hotkeysGetSampleRatio', 'hotkeysGetSelectedSlots', 'hotkeysGetAllCommandsAllSlotsUs', 'hotkeysGetNetBytesAllCommandsAllSlots', 'hotkeysGetCollectionStartTimeUnixMs', 'hotkeysGetCollectionDurationMs', 'hotkeysGetTotalCpuTimeUserMs', 'hotkeysGetTotalCpuTimeSysMs', 'hotkeysGetTotalNetBytes', 'hotkeysGetByCpuTimeUs', 'hotkeysGetByNetBytes', 'hotkeysGetSampledCommandsSelectedSlotsUs', 'hotkeysGetAllCommandsSelectedSlotsUs', 'hotkeysGetNetBytesSampledCommandsSelectedSlots', 'hotkeysGetNetBytesAllCommandsSelectedSlots')  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        hotkeysGetTrackingActive: bool  #214 (line in Coconut source)
        hotkeysGetSampleRatio: int  #214 (line in Coconut source)
        hotkeysGetSelectedSlots: _coconut.typing.Sequence[HotkeysSlotRange]  #214 (line in Coconut source)
        hotkeysGetAllCommandsAllSlotsUs: int  #214 (line in Coconut source)
        hotkeysGetNetBytesAllCommandsAllSlots: int  #214 (line in Coconut source)
        hotkeysGetCollectionStartTimeUnixMs: int  #214 (line in Coconut source)
        hotkeysGetCollectionDurationMs: int  #214 (line in Coconut source)
        hotkeysGetTotalCpuTimeUserMs: Maybe[int]  #214 (line in Coconut source)
        hotkeysGetTotalCpuTimeSysMs: Maybe[int]  #214 (line in Coconut source)
        hotkeysGetTotalNetBytes: Maybe[int]  #214 (line in Coconut source)
        hotkeysGetByCpuTimeUs: Maybe[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, int])]]  #214 (line in Coconut source)
        hotkeysGetByNetBytes: Maybe[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, int])]]  #214 (line in Coconut source)
        hotkeysGetSampledCommandsSelectedSlotsUs: Maybe[int]  #214 (line in Coconut source)
        hotkeysGetAllCommandsSelectedSlotsUs: Maybe[int]  #214 (line in Coconut source)
        hotkeysGetNetBytesSampledCommandsSelectedSlots: Maybe[int]  #214 (line in Coconut source)
        hotkeysGetNetBytesAllCommandsSelectedSlots: Maybe[int]  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hotkeysGetTrackingActive, hotkeysGetSampleRatio, hotkeysGetSelectedSlots, hotkeysGetAllCommandsAllSlotsUs, hotkeysGetNetBytesAllCommandsAllSlots, hotkeysGetCollectionStartTimeUnixMs, hotkeysGetCollectionDurationMs, hotkeysGetTotalCpuTimeUserMs, hotkeysGetTotalCpuTimeSysMs, hotkeysGetTotalNetBytes, hotkeysGetByCpuTimeUs, hotkeysGetByNetBytes, hotkeysGetSampledCommandsSelectedSlotsUs, hotkeysGetAllCommandsSelectedSlotsUs, hotkeysGetNetBytesSampledCommandsSelectedSlots, hotkeysGetNetBytesAllCommandsSelectedSlots,) = _coconut.data_field_getters(16)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)

    @staticmethod  #236 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, HotkeysGetResponse]:  #237 (line in Coconut source)
        _coconut_case_match_to_0 = r  #238 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_match_set_name_payload = _coconut.unmatched  #239 (line in Coconut source)
            payload = _coconut.unmatched  #239 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, MultiBulk if TYPE_CHECKING or _coconut_type(MultiBulk) is _coconut_type else _coconut_checkable(MultiBulk)):  #239 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_0, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #239 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_temp_20[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #239 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #239 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22[0]  #239 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 1):  #239 (line in Coconut source)
                            _coconut_match_set_name_payload = _coconut_match_temp_23[0]  #239 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #239 (line in Coconut source)
        if _coconut_case_match_check_0:  #239 (line in Coconut source)
            payload = _coconut_match_set_name_payload  #239 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #239 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case MultiBulk(Just([payload]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #239 (line in Coconut source)
            return _coconut_tail_call_of(decode)(HotkeysGetResponse, payload)  #240 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #241 (line in Coconut source)
            return _coconut_tail_call_of(record)(HotkeysGetResponse, _HOTKEYS, r)  #242 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hotkeysGetTrackingActive', 'hotkeysGetSampleRatio', 'hotkeysGetSelectedSlots', 'hotkeysGetAllCommandsAllSlotsUs', 'hotkeysGetNetBytesAllCommandsAllSlots', 'hotkeysGetCollectionStartTimeUnixMs', 'hotkeysGetCollectionDurationMs', 'hotkeysGetTotalCpuTimeUserMs', 'hotkeysGetTotalCpuTimeSysMs', 'hotkeysGetTotalNetBytes', 'hotkeysGetByCpuTimeUs', 'hotkeysGetByNetBytes', 'hotkeysGetSampledCommandsSelectedSlotsUs', 'hotkeysGetAllCommandsSelectedSlotsUs', 'hotkeysGetNetBytesSampledCommandsSelectedSlots', 'hotkeysGetNetBytesAllCommandsSelectedSlots'))  #242 (line in Coconut source)

_HOTKEYS = (  #245 (line in Coconut source)
    "tracking-active",  #246 (line in Coconut source)
    "sample-ratio",  #247 (line in Coconut source)
    "selected-slots",  #248 (line in Coconut source)
    "all-commands-all-slots-us",  #249 (line in Coconut source)
    "net-bytes-all-commands-all-slots",  #250 (line in Coconut source)
    "collection-start-time-unix-ms",  #251 (line in Coconut source)
    "collection-duration-ms",  #252 (line in Coconut source)
    "total-cpu-time-user-ms",  #253 (line in Coconut source)
    "total-cpu-time-sys-ms",  #254 (line in Coconut source)
    "total-net-bytes",  #255 (line in Coconut source)
    "by-cpu-time-us",  #256 (line in Coconut source)
    "by-net-bytes",  #257 (line in Coconut source)
    "sampled-commands-selected-slots-us",  #258 (line in Coconut source)
    "all-commands-selected-slots-us",  #259 (line in Coconut source)
    "net-bytes-sampled-commands-selected-slots",  #260 (line in Coconut source)
    "net-bytes-all-commands-selected-slots")  #261 (line in Coconut source)


#: hotkeysGet :: RedisCtx m f => m (f HotkeysGetResponse)
#:  -- returns tracking results and metadata from the current or most recent hotkeys tracking session
hotkeysGet: Returning[HotkeysGetResponse] = sendRequest(  #267 (line in Coconut source)
    HotkeysGetResponse, ["HOTKEYS", "GET"])  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #267 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def hotkeysStart(metrics: _coconut.typing.Sequence[HotkeysMetric]) -> Returning[Status]:  #272 (line in Coconut source)
    """
    hotkeysStart :: RedisCtx m f => NonEmpty HotkeysMetric -> m (f Status)
    -- starts hotkeys tracking
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(hotkeysStartOpts)(metrics, defaultHotkeysStartOpts)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hotkeysStart)  #272 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def hotkeysStartOpts(  #280 (line in Coconut source)
    metrics: _coconut.typing.Sequence[HotkeysMetric],  #281 (line in Coconut source)
    opts: HotkeysStartOpts  #282 (line in Coconut source)
    ) -> Returning[Status]:  #283 (line in Coconut source)
    """
    hotkeysStartOpts :: RedisCtx m f => NonEmpty HotkeysMetric -> HotkeysStartOpts -> m (f Status)
    -- starts hotkeys tracking
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #288 (line in Coconut source)
        Status, [  #289 (line in Coconut source)
            "HOTKEYS",  #291 (line in Coconut source)
            "START",  #292 (line in Coconut source)
            "METRICS",  #293 (line in Coconut source)
            len(metrics),  #294 (line in Coconut source)
            *metrics,  #295 (line in Coconut source)
            *option(opts.hotkeysStartTopKCount, "COUNT"),  #296 (line in Coconut source)
            *option(opts.hotkeysStartDurationSeconds, "DURATION"),  #297 (line in Coconut source)
            *option(opts.hotkeysStartSampleRatio, "SAMPLE"),  #298 (line in Coconut source)
            *maybe([], lambda slots: ["SLOTS", len(slots), *slots], opts.hotkeysStartSlots)])  #299 (line in Coconut source)


#: hotkeysStop :: RedisCtx m f => m (f Status)
#:  -- stops hotkeys tracking
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hotkeysStartOpts)  #280 (line in Coconut source)


hotkeysStop: Returning[Status] = sendRequest(Status, ["HOTKEYS", "STOP"])  #306 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #306 (line in Coconut source)


#: hotkeysReset :: RedisCtx m f => m (f Status)
#:  -- release the resources used for hotkey tracking
hotkeysReset: Returning[Status] = sendRequest(Status, ["HOTKEYS", "RESET"])  #311 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #311 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def configGet(parameters: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]]:  #314 (line in Coconut source)
    """
    configGet :: RedisCtx m f => NonEmpty ByteString -> m (f [(ByteString, ByteString)])
    -- get the value of a configuration parameter
    """  #318 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]  #319 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, bytes])]', _coconut_type_expr_4], ["CONFIG", "GET", *parameters])  #319 (line in Coconut source)


#: configResetstat :: RedisCtx m f => m (f Status)
#:  -- reset the stats returned by INFO
if not TYPE_CHECKING: _coconut_lazy_annotate_def(configGet)  #314 (line in Coconut source)


configResetstat: Returning[Status] = sendRequest(Status, ["CONFIG", "RESETSTAT"])  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #324 (line in Coconut source)


#: configRewrite :: RedisCtx m f => m (f Status)
#:  -- rewrite the configuration file with the in memory configuration
configRewrite: Returning[Status] = sendRequest(Status, ["CONFIG", "REWRITE"])  #329 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #329 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def configSet(parameter: ByteString, value: ByteString) -> Returning[Status]:  #332 (line in Coconut source)
    """
    configSet :: RedisCtx m f => ByteString -> ByteString -> m (f Status)
    -- set a configuration parameter to the given value
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CONFIG", "SET", parameter, value])  #337 (line in Coconut source)


#: dbsize :: RedisCtx m f => m (f Integer)
#:  -- return the number of keys in the selected database
if not TYPE_CHECKING: _coconut_lazy_annotate_def(configSet)  #332 (line in Coconut source)


dbsize: Returning[int] = sendRequest(int, ["DBSIZE",])  #342 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #342 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def debugObject(key: ByteString) -> Returning[bytes]:  #345 (line in Coconut source)
    """
    debugObject :: RedisCtx m f => ByteString -> m (f ByteString)
    -- get debugging information about a key
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["DEBUG", "OBJECT", key])  #350 (line in Coconut source)


#: flushall :: RedisCtx m f => m (f Status)
#:  -- remove all keys from all databases
if not TYPE_CHECKING: _coconut_lazy_annotate_def(debugObject)  #345 (line in Coconut source)


flushall: Returning[Status] = sendRequest(Status, ["FLUSHALL",])  #355 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #355 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def flushallOpts(opts: FlushOpts) -> Returning[Status]:  #358 (line in Coconut source)
    """
    flushallOpts :: RedisCtx m f => FlushOpts -> m (f Status)
    -- remove all keys from the current database
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FLUSHALL", opts])  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushallOpts)  #358 (line in Coconut source)


class _coconut_union_FlushOpts(_coconut.union_base):  #366 (line in Coconut source)
    """
    data FlushOpts = FlushOptsSync | FlushOptsAsync
    """  #369 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    if TYPE_CHECKING:  #366 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FlushOptsSync], _coconut.typing.Type[FlushOptsAsync]], ...]]'  #366 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FlushOpts]]'  #366 (line in Coconut source)
    else:  #366 (line in Coconut source)
        _coconut_union_variants = ('FlushOptsSync', 'FlushOptsAsync')  #366 (line in Coconut source)

    if TYPE_CHECKING:  #374 (line in Coconut source)
        def __encode__(self: FlushOpts) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #374 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #374 (line in Coconut source)
                if _coconut.isinstance(self, FlushOptsSync) or _coconut.isinstance(self, FlushOptsAsync):  #374 (line in Coconut source)
                    pass  #374 (line in Coconut source)
                else:  #374 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #374 (line in Coconut source)
            if _coconut.isinstance(self, FlushOptsSync):  #376 (line in Coconut source)
                return b"SYNC"  #376 (line in Coconut source)
            if _coconut.isinstance(self, FlushOptsAsync):  #377 (line in Coconut source)
                return b"ASYNC"  #377 (line in Coconut source)


            #: flushdb :: RedisCtx m f => m (f Status)
            #:  -- remove all keys from the current database
            raise _coconut.NotImplementedError  #374 (line in Coconut source)
    else:  #374 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #374 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #374 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #374 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #374 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
            if not _coconut_match_check_4:  #376 (line in Coconut source)
                if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #376 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, FlushOptsSync):  #376 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is FlushOptsSync and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, FlushOptsSync, 'FlushOptsSync', 0)  #376 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #376 (line in Coconut source)
                            if not _coconut_match_kwargs:  #376 (line in Coconut source)
                                _coconut_match_check_4 = True  #376 (line in Coconut source)
                if _coconut_match_check_4:  #376 (line in Coconut source)

                    return b"SYNC"  #376 (line in Coconut source)

            if not _coconut_match_check_4:  #377 (line in Coconut source)
                if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #377 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, FlushOptsAsync):  #377 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is FlushOptsAsync and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, FlushOptsAsync, 'FlushOptsAsync', 0)  #377 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #377 (line in Coconut source)
                            if not _coconut_match_kwargs:  #377 (line in Coconut source)
                                _coconut_match_check_4 = True  #377 (line in Coconut source)
                if _coconut_match_check_4:  #377 (line in Coconut source)

                    return b"ASYNC"  #377 (line in Coconut source)





            if _coconut_match_check_4 is False:  #374 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #366 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FlushOpts = _coconut.class_named(_coconut_py_str('FlushOpts'))(_coconut_union_FlushOpts)  #366 (line in Coconut source)
class FlushOptsSync(_coconut_union_FlushOpts, _coconut.collections.namedtuple("FlushOptsSync", ()), _coconut.union_variant):  #370 (line in Coconut source)
    __slots__ = ()  #370 (line in Coconut source)
    _coconut_is_data = True  #370 (line in Coconut source)
    __match_args__ = ()  #370 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #370 (line in Coconut source)
    def __eq__(self, other):  #370 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #370 (line in Coconut source)
    def __hash__(self):  #370 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #370 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #370 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #370 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #370 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #370 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #370 (line in Coconut source)

class FlushOptsAsync(_coconut_union_FlushOpts, _coconut.collections.namedtuple("FlushOptsAsync", ()), _coconut.union_variant):  #371 (line in Coconut source)
    __slots__ = ()  #371 (line in Coconut source)
    _coconut_is_data = True  #371 (line in Coconut source)
    __match_args__ = ()  #371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #371 (line in Coconut source)
    def __eq__(self, other):  #371 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #371 (line in Coconut source)
    def __hash__(self):  #371 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #371 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #371 (line in Coconut source)


if TYPE_CHECKING:  #366 (line in Coconut source)
    FlushOpts: _coconut.typing.TypeAlias = FlushOptsSync | FlushOptsAsync  #366 (line in Coconut source)
else:  #366 (line in Coconut source)
    _coconut_union_FlushOpts.__union_variants__ = (FlushOptsSync, FlushOptsAsync)  #366 (line in Coconut source)
    _coconut_union_FlushOpts.__union__ = _coconut_union_FlushOpts  #366 (line in Coconut source)
    FlushOpts = _coconut_union_FlushOpts  #366 (line in Coconut source)

flushdb: Returning[Status] = sendRequest(Status, ["FLUSHDB",])  #382 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def flushdbOpts(opts: FlushOpts) -> Returning[Status]:  #385 (line in Coconut source)
    """
    flushdbOpts :: RedisCtx m f => FlushOpts -> m (f Status)
    -- remove all keys from the current database
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FLUSHDB", opts])  #390 (line in Coconut source)


#: info :: RedisCtx m f => m (f ByteString)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushdbOpts)  #385 (line in Coconut source)


info: Returning[bytes] = sendRequest(bytes, ["INFO",])  #394 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #394 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def infoSection(section: ByteString) -> Returning[bytes]:  #397 (line in Coconut source)
    """
    infoSection :: RedisCtx m f => ByteString -> m (f ByteString)
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["INFO", section])  #401 (line in Coconut source)


#: lastsave :: RedisCtx m f => m (f Integer)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(infoSection)  #397 (line in Coconut source)


lastsave: Returning[int] = sendRequest(int, ["LASTSAVE",])  #405 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #405 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def slaveof(host: ByteString, port: ByteString) -> Returning[Status]:  #408 (line in Coconut source)
    """
    slaveof :: RedisCtx m f => ByteString -> ByteString -> m (f Status)
    -- make the server a slave of another instance, or promote it as master
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["SLAVEOF", host, port])  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slaveof)  #408 (line in Coconut source)


class Slowlog(_coconut.NamedTuple("Slowlog", [("slowlogId", 'int'), ("slowlogTimestamp", 'int'), ("slowlogMicros", 'int'), ("slowlogCmd", '_coconut.typing.Sequence[bytes]'), ("slowlogClientIpAndPort", 'Maybe[bytes]'), ("slowlogClientName", 'Maybe[bytes]')])):  #416 (line in Coconut source)
    """
    data Slowlog = Slowlog {..}
    -- a single entry from the slowlog
    """  #427 (line in Coconut source)


    __slots__ = ()  #416 (line in Coconut source)
    _coconut_is_data = True  #416 (line in Coconut source)
    __match_args__ = ('slowlogId', 'slowlogTimestamp', 'slowlogMicros', 'slowlogCmd', 'slowlogClientIpAndPort', 'slowlogClientName')  #416 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #416 (line in Coconut source)
    def __eq__(self, other):  #416 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #416 (line in Coconut source)
    def __hash__(self):  #416 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #416 (line in Coconut source)
    if not TYPE_CHECKING:  #416 (line in Coconut source)
        slowlogId: int  #416 (line in Coconut source)
        slowlogTimestamp: int  #416 (line in Coconut source)
        slowlogMicros: int  #416 (line in Coconut source)
        slowlogCmd: _coconut.typing.Sequence[bytes]  #416 (line in Coconut source)
        slowlogClientIpAndPort: Maybe[bytes]  #416 (line in Coconut source)
        slowlogClientName: Maybe[bytes]  #416 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #416 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #416 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #416 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #416 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #416 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slowlogId, slowlogTimestamp, slowlogMicros, slowlogCmd, slowlogClientIpAndPort, slowlogClientName,) = _coconut.data_field_getters(6)  #416 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #416 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slowlogId', 'slowlogTimestamp', 'slowlogMicros', 'slowlogCmd', 'slowlogClientIpAndPort', 'slowlogClientName'))  #416 (line in Coconut source)

@_coconut_tco  #430 (line in Coconut source)
def slowlogGet(n: int) -> Returning[_coconut.typing.Sequence[Slowlog]]:  #430 (line in Coconut source)
    """
    slowlogGet :: RedisCtx m f => Integer -> m (f [Slowlog])
    """  #433 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Slowlog]  #434 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Slowlog]', _coconut_type_expr_5], ["SLOWLOG", "GET", n])  #434 (line in Coconut source)


#: slowlogLen :: RedisCtx m f => m (f Integer)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(slowlogGet)  #430 (line in Coconut source)


slowlogLen: Returning[int] = sendRequest(int, ["SLOWLOG", "LEN"])  #438 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #438 (line in Coconut source)


#: slowlogReset :: RedisCtx m f => m (f Status)
slowlogReset: Returning[Status] = sendRequest(Status, ["SLOWLOG", "RESET"])  #442 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #442 (line in Coconut source)


#: time :: RedisCtx m f => m (f (Integer, Integer))
#:  -- return the current server time
_coconut_type_expr_6 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, int])  #447 (line in Coconut source)
time: Returning[(_coconut.typing.Tuple[int, int])] = sendRequest(_coconut.Annotated['(_coconut.tuple[int, int])', _coconut_type_expr_6], ["TIME",])  #447 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #447 (line in Coconut source)


__all__ = [  #450 (line in Coconut source)
    "bgrewriteaof",  #451 (line in Coconut source)
    "save",  #452 (line in Coconut source)
    "bgsave",  #453 (line in Coconut source)
    "bgsaveSchedule",  #454 (line in Coconut source)
    "clientGetname",  #455 (line in Coconut source)
    "clientId",  #456 (line in Coconut source)
    "clientList",  #457 (line in Coconut source)
    "clientPause",  #458 (line in Coconut source)
    "ReplyMode",  #459 (line in Coconut source)
    "On",  #460 (line in Coconut source)
    "Off",  #461 (line in Coconut source)
    "Skip",  #462 (line in Coconut source)
    "clientReply",  #463 (line in Coconut source)
    "clientUnpause",  #464 (line in Coconut source)
    "clientSetname",  #465 (line in Coconut source)
    "clientNoTouch",  #466 (line in Coconut source)
    "ClientSetInfoOpts",  #467 (line in Coconut source)
    "ClientSetInfoLibName",  #468 (line in Coconut source)
    "ClientSetInfoLibVer",  #469 (line in Coconut source)
    "clientSetinfo",  #470 (line in Coconut source)
    "commandCount",  #471 (line in Coconut source)
    "commandInfo",  #472 (line in Coconut source)
    "CommandListFilter",  #473 (line in Coconut source)
    "CommandListFilterByModule",  #474 (line in Coconut source)
    "CommandListFilterByAclCat",  #475 (line in Coconut source)
    "CommandListFilterByPattern",  #476 (line in Coconut source)
    "commandListOpts",  #477 (line in Coconut source)
    "commandList",  #478 (line in Coconut source)
    "HotkeysMetric",  #479 (line in Coconut source)
    "HotkeysMetricCPU",  #480 (line in Coconut source)
    "HotkeysMetricNET",  #481 (line in Coconut source)
    "HotkeysStartOpts",  #482 (line in Coconut source)
    "defaultHotkeysStartOpts",  #483 (line in Coconut source)
    "HotkeysSlotRange",  #484 (line in Coconut source)
    "HotkeysGetResponse",  #485 (line in Coconut source)
    "hotkeysGet",  #486 (line in Coconut source)
    "hotkeysStart",  #487 (line in Coconut source)
    "hotkeysStartOpts",  #488 (line in Coconut source)
    "hotkeysStop",  #489 (line in Coconut source)
    "hotkeysReset",  #490 (line in Coconut source)
    "configGet",  #491 (line in Coconut source)
    "configResetstat",  #492 (line in Coconut source)
    "configRewrite",  #493 (line in Coconut source)
    "configSet",  #494 (line in Coconut source)
    "dbsize",  #495 (line in Coconut source)
    "debugObject",  #496 (line in Coconut source)
    "flushall",  #497 (line in Coconut source)
    "flushallOpts",  #498 (line in Coconut source)
    "FlushOpts",  #499 (line in Coconut source)
    "FlushOptsSync",  #500 (line in Coconut source)
    "FlushOptsAsync",  #501 (line in Coconut source)
    "flushdb",  #502 (line in Coconut source)
    "flushdbOpts",  #503 (line in Coconut source)
    "info",  #504 (line in Coconut source)
    "infoSection",  #505 (line in Coconut source)
    "lastsave",  #506 (line in Coconut source)
    "slaveof",  #507 (line in Coconut source)
    "Slowlog",  #508 (line in Coconut source)
    "slowlogGet",  #509 (line in Coconut source)
    "slowlogLen",  #510 (line in Coconut source)
    "slowlogReset",  #511 (line in Coconut source)
    "time"]  #512 (line in Coconut source)
