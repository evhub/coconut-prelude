#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb389e1f3

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Database/Redis/Protocol.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Protocol: what goes over the wire between Redis and its
clients: requests, which are lists of bytes, and replies.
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)


class _coconut_union_Reply(_coconut.union_base):  #11 (line in Coconut source)
    """
    data Reply = SingleLine ByteString | Error ByteString | Integer Integer
               | Bulk (Maybe ByteString) | MultiBulk (Maybe [Reply])
    -- low-level representation of replies from the Redis server
    """  #16 (line in Coconut source)
    __slots__ = ()  #11 (line in Coconut source)
    if TYPE_CHECKING:  #11 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SingleLine], _coconut.typing.Type[Error], _coconut.typing.Type[Integer], _coconut.typing.Type[Bulk], _coconut.typing.Type[MultiBulk]], ...]]'  #11 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Reply]]'  #11 (line in Coconut source)
    else:  #11 (line in Coconut source)
        _coconut_union_variants = ('SingleLine', 'Error', 'Integer', 'Bulk', 'MultiBulk')  #11 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Reply = _coconut.class_named(_coconut_py_str('Reply'))(_coconut_union_Reply)  #11 (line in Coconut source)
class SingleLine(_coconut_union_Reply, _coconut.NamedTuple("SingleLine", [("line", 'bytes')]), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('line',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        line: bytes  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line',))  #17 (line in Coconut source)
class Error(_coconut_union_Reply, _coconut.NamedTuple("Error", [("message", 'bytes')]), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('message',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        message: bytes  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #18 (line in Coconut source)
class Integer(_coconut_union_Reply, _coconut.NamedTuple("Integer", [("n", 'int')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('n',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        n: int  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #19 (line in Coconut source)
class Bulk(_coconut_union_Reply, _coconut.NamedTuple("Bulk", [("contents", 'Maybe[bytes]')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('contents',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        contents: Maybe[bytes]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents',))  #20 (line in Coconut source)
class MultiBulk(_coconut_union_Reply, _coconut.NamedTuple("MultiBulk", [("replies", 'Maybe[_coconut.typing.Sequence[Reply]]')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('replies',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        replies: Maybe[_coconut.typing.Sequence[Reply]]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (replies,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('replies',))  #21 (line in Coconut source)


if TYPE_CHECKING:  #11 (line in Coconut source)
    Reply = SingleLine | Error | Integer | Bulk | MultiBulk  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    _coconut_union_Reply.__union_variants__ = (SingleLine, Error, Integer, Bulk, MultiBulk)  #11 (line in Coconut source)
    _coconut_union_Reply.__union__ = _coconut_union_Reply  #11 (line in Coconut source)
    Reply = _coconut_union_Reply  #11 (line in Coconut source)

class BadReply(Exception):  #24 (line in Coconut source)
    """What the server sent isn't a reply."""  #25 (line in Coconut source)


def renderRequest(request: _coconut.typing.Sequence[bytes]) -> bytes:  #28 (line in Coconut source)
    """
    renderRequest :: [ByteString] -> ByteString
    """  #31 (line in Coconut source)
    return b"".join([  #32 (line in Coconut source)
        b"*%d\r\n" % len(request),  #33 (line in Coconut source)
        *(b"$%d\r\n%b\r\n" % (len(arg), arg) for arg in request)])  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderRequest)  #28 (line in Coconut source)


def _exactly(reader: T.Any, size: int) -> bytes:  #38 (line in Coconut source)
    """The next size bytes, which a line's end has to come after."""  #39 (line in Coconut source)
    contents = reader.read(size + 2)  #40 (line in Coconut source)
    if len(contents) < size + 2:  #41 (line in Coconut source)
        raise EOFError()  #42 (line in Coconut source)
    if not contents.endswith(b"\r\n"):  #43 (line in Coconut source)
        raise BadReply(contents[-2:])  #44 (line in Coconut source)
    return contents[:-2]  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #38 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def reply(reader: T.Any) -> Reply:  #48 (line in Coconut source)
    """
    reply :: Scanner Reply
    -- the next reply from a file that's open for reading bytes. It raises
    --  EOFError if that ends too early, and BadReply if this isn't a reply
    """  #53 (line in Coconut source)
    line = reader.readline()  #54 (line in Coconut source)
    if not line.endswith(b"\r\n"):  #55 (line in Coconut source)
        raise BadReply(line) if line.endswith(b"\n") else EOFError()  #56 (line in Coconut source)
    return _coconut_tail_call_of(_reply)(line[:1], line[1:-2], reader)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reply)  #48 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    def _reply(kind: bytes, line: bytes, reader: T.Any) -> Reply:  #60 (line in Coconut source)
        """The rest of a reply, from the first character of its first line, and what's after that."""  #60 (line in Coconut source)

        if _coconut.bool():  #63 (line in Coconut source)
            _coconut_where_size_0 = _number(line)  #66 (line in Coconut source)
            return Bulk(  #63 (line in Coconut source)
                nothing if _coconut_where_size_0 < 0 else Just(_exactly(reader, _coconut_where_size_0)))  #64 (line in Coconut source)

        if _coconut.bool():  #67 (line in Coconut source)
            return SingleLine(line)  #67 (line in Coconut source)
        if _coconut.bool():  #68 (line in Coconut source)
            return Integer(_number(line))  #68 (line in Coconut source)
        if _coconut.bool():  #69 (line in Coconut source)
            _coconut_where_size_1 = _number(line)  #72 (line in Coconut source)
            return MultiBulk(  #69 (line in Coconut source)
                nothing if _coconut_where_size_1 < 0 else Just([reply(reader) for _ in range(_coconut_where_size_1)]))  #70 (line in Coconut source)

        if _coconut.bool():  #73 (line in Coconut source)
            return Error(line)  #73 (line in Coconut source)
        raise BadReply(kind + line)  #75 (line in Coconut source)


else:  #60 (line in Coconut source)
    @_coconut_match_params('0 kind, line, reader', {"kind": 'bytes', "line": 'bytes', "reader": 'T.Any', "return": 'Reply'})  #60 (line in Coconut source)
    def _reply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """The rest of a reply, from the first character of its first line, and what's after that."""  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("reader" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                if _coconut_match_args[0] == b"$":  #63 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #63 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("reader")  #63 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_0  #63 (line in Coconut source)
                    _coconut_match_set_name_reader = _coconut_match_temp_1  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                line = _coconut_match_set_name_line  #63 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #63 (line in Coconut source)

                _coconut_where_size_0 = _number(line)  #66 (line in Coconut source)
                return Bulk(  #63 (line in Coconut source)
                    nothing if _coconut_where_size_0 < 0 else Just(_exactly(reader, _coconut_where_size_0)))  #64 (line in Coconut source)


        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("line" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                if _coconut_match_args[0] == b"+":  #67 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[1]  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                line = _coconut_match_set_name_line  #67 (line in Coconut source)

                return SingleLine(line)  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("line" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                if _coconut_match_args[0] == b":":  #68 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[1]  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                line = _coconut_match_set_name_line  #68 (line in Coconut source)

                return Integer(_number(line))  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("reader" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                if _coconut_match_args[0] == b"*":  #69 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #69 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("reader")  #69 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_2  #69 (line in Coconut source)
                    _coconut_match_set_name_reader = _coconut_match_temp_3  #69 (line in Coconut source)
                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                        _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                line = _coconut_match_set_name_line  #69 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #69 (line in Coconut source)

                _coconut_where_size_1 = _number(line)  #72 (line in Coconut source)
                return MultiBulk(  #69 (line in Coconut source)
                    nothing if _coconut_where_size_1 < 0 else Just([reply(reader) for _ in range(_coconut_where_size_1)]))  #70 (line in Coconut source)


        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("line" not in _coconut_match_kwargs):  #73 (line in Coconut source)
                if _coconut_match_args[0] == b"-":  #73 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[1]  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                line = _coconut_match_set_name_line  #73 (line in Coconut source)

                return Error(line)  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("kind" not in _coconut_match_kwargs) and ("line" not in _coconut_match_kwargs):  #74 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_args[1]  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #74 (line in Coconut source)
                line = _coconut_match_set_name_line  #74 (line in Coconut source)

                raise BadReply(kind + line)  #75 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reply', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




def _number(line: bytes) -> int:  #78 (line in Coconut source)
    try:  #79 (line in Coconut source)
        return int(line)  #80 (line in Coconut source)
    except ValueError:  #81 (line in Coconut source)
        raise BadReply(line) from None  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #78 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "Reply",  #86 (line in Coconut source)
    "SingleLine",  #87 (line in Coconut source)
    "Error",  #88 (line in Coconut source)
    "Integer",  #89 (line in Coconut source)
    "Bulk",  #90 (line in Coconut source)
    "MultiBulk",  #91 (line in Coconut source)
    "BadReply",  #92 (line in Coconut source)
    "reply",  #93 (line in Coconut source)
    "renderRequest"]  #94 (line in Coconut source)
