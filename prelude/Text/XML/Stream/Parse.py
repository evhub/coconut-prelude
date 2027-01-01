#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x11bc5142

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Text/XML/Stream/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.XML.Stream.Parse (from the xml-conduit package): reading XML as a stream of events,
without having to keep the whole document. For small documents, Text.XML is easier.

A parser is a conduit that awaits events, and gives a Maybe, which is Nothing (without
having used any input) if the next element isn't what it's for:

    data Person(age: int, name: str)

    parsePerson = tag_("person", requireAttr("age"), age => (
        content |> fmap$(name => Person(int(age), name))
    ))
    parsePeople = tagNoAttr("people", many(parsePerson))

    runConduit(
        parseLBS(ParseSettings(), b'<people><person age="25">Michael</person></people>')
        .| force("people required", parsePeople)
    )
    # [Person(25, "Michael")]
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



import codecs as _codecs  #22 (line in Coconut source)
import html.entities as _entities  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)
from functools import partial as _partial  #25 (line in Coconut source)

from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import asTypeOf  #27 (line in Coconut source)
from prelude.base.classes import bind  #27 (line in Coconut source)
from prelude.base.classes import Monadic  #27 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.base.classes import seqM  #27 (line in Coconut source)
from prelude.base.do_notation import do  #28 (line in Coconut source)
from prelude.base.types import Either  #29 (line in Coconut source)
from prelude.base.types import Just  #29 (line in Coconut source)
from prelude.base.types import Left  #29 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.base.types import Nothing  #29 (line in Coconut source)
from prelude.base.types import Right  #29 (line in Coconut source)
from prelude.base.types import Unit  #29 (line in Coconut source)
from prelude.base.types import maybe  #29 (line in Coconut source)
from prelude.base.types import nothing  #29 (line in Coconut source)
import prelude.Data.Conduit.Combinators as _C  #40 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _then  #41 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #42 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #42 (line in Coconut source)
from prelude.Data.Conduit import _await_with  #42 (line in Coconut source)
from prelude.Data.Conduit import await_  #42 (line in Coconut source)
from prelude.Data.Conduit import fuse  #42 (line in Coconut source)
from prelude.Data.Conduit import fuseUpstream  #42 (line in Coconut source)
from prelude.Data.Conduit import leftover  #42 (line in Coconut source)
from prelude.Data.Conduit import mapOutput  #42 (line in Coconut source)
from prelude.Data.Conduit import yield_  #42 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import PositionRange  #53 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #54 (line in Coconut source)
from prelude.Data.XML.Types import Attributes  #55 (line in Coconut source)
from prelude.Data.XML.Types import Content  #55 (line in Coconut source)
from prelude.Data.XML.Types import ContentEntity  #55 (line in Coconut source)
from prelude.Data.XML.Types import ContentText  #55 (line in Coconut source)
from prelude.Data.XML.Types import Event  #55 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginDocument  #55 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginElement  #55 (line in Coconut source)
from prelude.Data.XML.Types import EventCDATA  #55 (line in Coconut source)
from prelude.Data.XML.Types import EventContent  #55 (line in Coconut source)
from prelude.Data.XML.Types import EventEndDocument  #55 (line in Coconut source)
from prelude.Data.XML.Types import EventEndElement  #55 (line in Coconut source)
from prelude.Data.XML.Types import Name  #55 (line in Coconut source)
from prelude.Data.XML.Types import _flat  #55 (line in Coconut source)
from prelude.Data.XML.Types import toName  #55 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import DecodeEntities  #71 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import DecodeIllegalCharacters  #71 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import ParseSettings  #71 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _encoding_of  #71 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _no_text  #71 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _parse_step  #71 (line in Coconut source)


#: type EventPos = (Maybe PositionRange, Event)
if TYPE_CHECKING:  #82 (line in Coconut source)
    EventPos = _coconut.TypeAliasType("EventPos", '(_coconut.typing.Tuple[Maybe[PositionRange], Event])')  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    EventPos = _coconut_type_alias('EventPos', '(_coconut.typing.Tuple[Maybe[PositionRange], Event])', _coconut.globals())  #82 (line in Coconut source)



@_coconut_tco  #85 (line in Coconut source)
def decodeXmlEntities(name: str) -> Content:  #85 (line in Coconut source)
    """
    decodeXmlEntities :: DecodeEntities
    -- leaves an entity that isn't one of XML's five as it is
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(ContentEntity)(name)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeXmlEntities)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def decodeHtmlEntities(name: str) -> Content:  #93 (line in Coconut source)
    """
    decodeHtmlEntities :: DecodeEntities
    -- knows the entities of HTML too
    """  #97 (line in Coconut source)
    if name in _entities.name2codepoint:  #100 (line in Coconut source)
        return _coconut_tail_call_of(ContentText)(chr(_entities.name2codepoint[name]))  #99 (line in Coconut source)
    return _coconut_tail_call_of(ContentEntity)(name)  #101 (line in Coconut source)


# Events from documents:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHtmlEntities)  #93 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _stepping(step: T.Any, state: T.Any) -> Conduit[T.Any, T.Any]:  #108 (line in Coconut source)
    """A conduit from one of Internal's step functions."""  #109 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        @_coconut_tco  #111 (line in Coconut source)
        def _coconut_where_on_input_0(x: Maybe[T.Any]) -> Conduit[T.Any, T.Any]:  #111 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #111 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #111 (line in Coconut source)
                    pass  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #111 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #116 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #113 (line in Coconut source)
                _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #113 (line in Coconut source)
                new_state, _coconut_case_outputs_0 = step(state, _coconut_case_x_0)  #114 (line in Coconut source)
                return _then(_C.yieldMany(_coconut_case_outputs_0), lambda: _stepping(step, new_state))  #115 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #116 (line in Coconut source)
            if _coconut.is_instance(x, _coconut_case_instance_0):  #116 (line in Coconut source)
                ended, _coconut_case_outputs_1 = step(state, None)  #117 (line in Coconut source)
                return _then(  #118 (line in Coconut source)
                    _C.yieldMany(_coconut_case_outputs_1), lambda: _C.yieldMany(step(ended, None)[1]))  #119 (line in Coconut source)


            raise _coconut.NotImplementedError  #111 (line in Coconut source)
    else:  #111 (line in Coconut source)
        @_coconut_tco  #111 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": 'Conduit[T.Any, T.Any]'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "Conduit": lambda: Conduit})  #111 (line in Coconut source)
        def _coconut_where_on_input_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
            if not _coconut_match_check_0:  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #113 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #113 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_0 = True  #113 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #113 (line in Coconut source)
                            _coconut_match_check_0 = None  #113 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    x = _coconut_match_set_name_x  #113 (line in Coconut source)

                    new_state, outputs = step(state, x)  #114 (line in Coconut source)
                    return _coconut_tail_call_of(_then)(_C.yieldMany(outputs), lambda: _stepping(step, new_state))  #115 (line in Coconut source)

            if not _coconut_match_check_0:  #116 (line in Coconut source)
                if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #116 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_0 = True  #116 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #116 (line in Coconut source)
                            _coconut_match_check_0 = None  #116 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)

                    ended, outputs = step(state, None)  #117 (line in Coconut source)
                    return _coconut_tail_call_of(_then)(  #118 (line in Coconut source)
                        _C.yieldMany(outputs), lambda: _C.yieldMany(step(ended, None)[1]))  #119 (line in Coconut source)



            if not _coconut_match_check_0:  #111 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #111 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_0)  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stepping)  #108 (line in Coconut source)


class _Undecoded(_coconut.NamedTuple("_Undecoded", [("start", 'bytes')])):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('start',)  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        start: bytes  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start,) = _coconut.data_field_getters(1)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start',))  #123 (line in Coconut source)


if TYPE_CHECKING:  #126 (line in Coconut source)
    def _decode_step(state: T.Any, chunk: _coconut.typing.Optional[bytes]) -> (_coconut.typing.Tuple[T.Any, T.List[str]]):  #126 (line in Coconut source)
        """Decodes bytes, once there are enough of them to know how."""  #126 (line in Coconut source)

        if _coconut.isinstance(state, _Undecoded):  #129 (line in Coconut source)
            start = state.start  #129 (line in Coconut source)
            found = start + (chunk or b"")  #130 (line in Coconut source)
            # (it might be the beginning of a declaration, or already is one)
            declared = b"<?xml".startswith(found[:5]) and b"?>" not in found  #132 (line in Coconut source)
            if chunk is not None and (len(found) < 4 or declared):  #133 (line in Coconut source)
                return (_Undecoded(found), [])  #134 (line in Coconut source)
            name, skipped = _encoding_of(found)  #135 (line in Coconut source)
            _coconut_case_decoder_0 = _codecs.getincrementaldecoder(name)()  #136 (line in Coconut source)
            return (_coconut_case_decoder_0, [_coconut_case_decoder_0.decode(found[skipped:], chunk is None),])  #137 (line in Coconut source)
        _coconut_case_decoder_1 = state  #138 (line in Coconut source)
        _coconut_where_text_0 = _coconut_case_decoder_1.decode(chunk or b"", chunk is None)  #139 (line in Coconut source)


        return (_coconut_case_decoder_1, [_coconut_where_text_0,] if _coconut_where_text_0 else [])  #138 (line in Coconut source)

else:  #126 (line in Coconut source)
    @_coconut_match_params('1 state, chunk', {"state": 'T.Any', "chunk": '_coconut.typing.Optional[bytes]', "return": '(_coconut.typing.Tuple[T.Any, T.List[str]])'})  #126 (line in Coconut source)
    def _decode_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
        """Decodes bytes, once there are enough of them to know how."""  #126 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #126 (line in Coconut source)
        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Undecoded):  #129 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Undecoded and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, _Undecoded, '_Undecoded', 1)  #129 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_5  #129 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_6[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                start = _coconut_match_set_name_start  #129 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #129 (line in Coconut source)

                found = start + (chunk or b"")  #130 (line in Coconut source)

                declared = b"<?xml".startswith(found[:5]) and b"?>" not in found  #132 (line in Coconut source)
                if chunk is not None and (len(found) < 4 or declared):  #133 (line in Coconut source)
                    return (_Undecoded(found), [])  #134 (line in Coconut source)
                name, skipped = _encoding_of(found)  #135 (line in Coconut source)
                decoder = _codecs.getincrementaldecoder(name)()  #136 (line in Coconut source)
                return (decoder, [decoder.decode(found[skipped:], chunk is None),])  #137 (line in Coconut source)

        if not _coconut_match_check_1:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("decoder" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("decoder")  #138 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #138 (line in Coconut source)
                _coconut_match_set_name_decoder = _coconut_match_temp_7  #138 (line in Coconut source)
                _coconut_match_set_name_chunk = _coconut_match_temp_8  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_1 = True  #138 (line in Coconut source)
            if _coconut_match_check_1:  #138 (line in Coconut source)
                decoder = _coconut_match_set_name_decoder  #138 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #138 (line in Coconut source)

                _coconut_where_text_0 = decoder.decode(chunk or b"", chunk is None)  #139 (line in Coconut source)


                return (decoder, [_coconut_where_text_0,] if _coconut_where_text_0 else [])  #138 (line in Coconut source)


        if _coconut_match_check_1 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decode_step', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




@_coconut_tco  #142 (line in Coconut source)
def detectUtf() -> Conduit[bytes, str]:  #142 (line in Coconut source)
    """
    detectUtf :: MonadThrow m => ConduitT ByteString Text m ()
    -- decodes a document, whose encoding is known from its byte order mark,
    --  or its first characters, or the encoding that it says it has
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(_stepping)(_decode_step, _Undecoded(b""))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(detectUtf)  #142 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def parseBytes(settings: ParseSettings) -> Conduit[bytes, Event]:  #151 (line in Coconut source)
    """
    parseBytes :: MonadThrow m => ParseSettings -> ConduitT ByteString Event m ()
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(mapOutput)(_coconut.operator.itemgetter((1)), parseBytesPos(settings))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBytes)  #151 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def parseBytesPos(settings: ParseSettings) -> Conduit[bytes, EventPos]:  #158 (line in Coconut source)
    """
    parseBytesPos :: MonadThrow m => ParseSettings -> ConduitT ByteString EventPos m ()
    -- with where each event is in the document
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(detectUtf(), parseTextPos(settings))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBytesPos)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def parseText(settings: ParseSettings) -> Conduit[str, Event]:  #166 (line in Coconut source)
    """
    parseText :: MonadThrow m => ParseSettings -> ConduitT Text Event m ()
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(mapOutput)(_coconut.operator.itemgetter((1)), parseTextPos(settings))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def parseTextPos(settings: ParseSettings) -> Conduit[str, EventPos]:  #173 (line in Coconut source)
    """
    parseTextPos :: MonadThrow m => ParseSettings -> ConduitT Text EventPos m ()
    -- throws a ParseError (from Data.Conduit.Attoparsec) at the first thing
    --  that isn't XML, after the events before it. That every element ends
    --  is for whatever reads the events to check.
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(  #180 (line in Coconut source)
        (seqM)(  #182 (line in Coconut source)
        yield_((nothing, EventBeginDocument())),  #181 (line in Coconut source)
        _stepping(_partial(_parse_step, settings), _no_text)),  #182 (line in Coconut source)
        yield_((nothing, EventEndDocument())))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTextPos)  #173 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def parseFile(settings: ParseSettings, path: str) -> ConduitT[T.Any, Event, Unit]:  #187 (line in Coconut source)
    """
    parseFile :: MonadResource m => ParseSettings -> FilePath -> ConduitT i Event m ()
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(_C.sourceFile(path), parseBytes(settings))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFile)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def parseLBS(settings: ParseSettings, document: bytes) -> ConduitT[T.Any, Event, Unit]:  #194 (line in Coconut source)
    """
    parseLBS :: MonadThrow m => ParseSettings -> ByteString -> ConduitT i Event m ()
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(yield_(document), parseBytes(settings))  #198 (line in Coconut source)


# What can go wrong:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS)  #194 (line in Coconut source)


class XmlException(Exception):  #204 (line in Coconut source)
    """
    data XmlException
        = XmlException {xmlErrorMessage :: String, xmlBadInput :: Maybe Event}
        | InvalidEndElement Name (Maybe Event)
        | InvalidEntity String (Maybe Event)
        | MissingAttribute String
        | UnparsedAttributes [(Name, [Content])]
    -- catch this for any of them
    """  #213 (line in Coconut source)

    def __init__(  #215 (line in Coconut source)
        self,  #216 (line in Coconut source)
        xmlErrorMessage: str,  #217 (line in Coconut source)
        xmlBadInput: Maybe[Event]=nothing  #218 (line in Coconut source)
        ) -> None:  #219 (line in Coconut source)
        super().__init__(xmlErrorMessage, xmlBadInput)  #220 (line in Coconut source)
        self.xmlErrorMessage = xmlErrorMessage  # NOQA (an exception's fields)  #221 (line in Coconut source)
        self.xmlBadInput = xmlBadInput  # NOQA (an exception's fields)  #222 (line in Coconut source)


    @_coconut_tco  #224 (line in Coconut source)
    def __str__(self) -> str:  #224 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #224 (line in Coconut source)
            f"Error while parsing XML: {self.xmlErrorMessage}",  #225 (line in Coconut source)
            lambda event: f"Error while parsing XML event {event!r}: {self.xmlErrorMessage}",  #226 (line in Coconut source)
            self.xmlBadInput)  #227 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #224 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #224 (line in Coconut source)

class InvalidEndElement(XmlException):  #231 (line in Coconut source)
    """
    InvalidEndElement :: Name -> Maybe Event -> XmlException
    -- what there was where the element with this name should have ended
    """  #235 (line in Coconut source)

    def __init__(self, name: Name, event: Maybe[Event]) -> None:  #237 (line in Coconut source)
        super().__init__(  #238 (line in Coconut source)
            f"expected </{name.nameLocalName}>, got {maybe('nothing', repr, event)}",  #239 (line in Coconut source)
            event)  #240 (line in Coconut source)
        self.name = name  # NOQA (an exception's fields)  #242 (line in Coconut source)


    def __str__(self) -> str:  #244 (line in Coconut source)
        return f"Error while parsing XML event: {self.xmlErrorMessage}"  #244 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #244 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #244 (line in Coconut source)

class InvalidEntity(XmlException):  #247 (line in Coconut source)
    """
    InvalidEntity :: String -> Maybe Event -> XmlException
    """  #250 (line in Coconut source)


class MissingAttribute(XmlException):  #253 (line in Coconut source)
    """
    MissingAttribute :: String -> XmlException
    """  #256 (line in Coconut source)

    def __str__(self) -> str:  #258 (line in Coconut source)
        return f"Missing required attribute: {self.xmlErrorMessage}"  #258 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #258 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #258 (line in Coconut source)

class UnparsedAttributes(XmlException):  #261 (line in Coconut source)
    """
    UnparsedAttributes :: [(Name, [Content])] -> XmlException
    """  #264 (line in Coconut source)

    def __init__(self, attributes: Attributes) -> None:  #266 (line in Coconut source)
        super().__init__(f"{len(attributes)} remaining unparsed attributes")  #267 (line in Coconut source)
        self.attributes = attributes  # NOQA (an exception's fields)  #268 (line in Coconut source)


    # Matching names:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's fields)  #268 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's fields)  #268 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #274 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #281 (line in Coconut source)
if TYPE_CHECKING:  #274 (line in Coconut source)
    class _coconut_data_fields_NameMatcher(_coconut.typing.Tuple['_coconut.typing.Callable[[Name], Maybe[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #274 (line in Coconut source)
        __match_args__ = ('runNameMatcher',)  #274 (line in Coconut source)
        def __new__(cls, runNameMatcher: '_coconut.typing.Callable[[Name], Maybe[_coconut_typevar_A_0]]'):  #274 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #274 (line in Coconut source)
        @_coconut.property  #274 (line in Coconut source)
        def runNameMatcher(self) -> '_coconut.typing.Callable[[Name], Maybe[_coconut_typevar_A_0]]':  #274 (line in Coconut source)
            raise _coconut.NotImplementedError()  #274 (line in Coconut source)
else:  #274 (line in Coconut source)
    class _coconut_data_fields_NameMatcher(_coconut.NamedTuple("NameMatcher", [("runNameMatcher", '_coconut.typing.Callable[[Name], Maybe[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #274 (line in Coconut source)
        __slots__ = ()  #274 (line in Coconut source)
class NameMatcher(_coconut_data_fields_NameMatcher[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #274 (line in Coconut source)
    """
    newtype NameMatcher a = NameMatcher {runNameMatcher :: Name -> Maybe a}
    -- an Alternative. Wherever a function takes one, a Name or a str is one
    --  for just that name.
    """  #279 (line in Coconut source)

    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ('runNameMatcher',)  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        runNameMatcher: _coconut.typing.Callable[[Name], Maybe[_coconut_typevar_A_0]]  #274 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #274 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #274 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #274 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #274 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #274 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #274 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runNameMatcher,) = _coconut.data_field_getters(1)  #274 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #274 (line in Coconut source)

    def __fmap__(  #281 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> NameMatcher[_coconut_typevar_B_0]:  #282 (line in Coconut source)
        return NameMatcher(  #281 (line in Coconut source)
            lambda name: fmap(func, self.runNameMatcher(name)))  #282 (line in Coconut source)


    @staticmethod  #285 (line in Coconut source)
    def __pure__(x: T.Any) -> NameMatcher[T.Any]:  #286 (line in Coconut source)
        return NameMatcher(const(Just(x)))  #286 (line in Coconut source)


    def __ap__(self, other: T.Any) -> NameMatcher[T.Any]:  #288 (line in Coconut source)
        return NameMatcher(  #289 (line in Coconut source)
            lambda name: (bind)(self.runNameMatcher(name),  #290 (line in Coconut source)
                (lambda func: fmap(func, other.runNameMatcher(name)))))  #291 (line in Coconut source)


    @staticmethod  #295 (line in Coconut source)
    def __empty__() -> NameMatcher[T.Any]:  #296 (line in Coconut source)
        return NameMatcher(const(nothing))  #296 (line in Coconut source)


    def __alt__(self, other: T.Any) -> NameMatcher[T.Any]:  #298 (line in Coconut source)
        return NameMatcher(  #299 (line in Coconut source)
            lambda name: maybe(  #300 (line in Coconut source)
                _matcher(other).runNameMatcher(name), Just, self.runNameMatcher(name)))  #301 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runNameMatcher',))  #299 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #306 (line in Coconut source)
if TYPE_CHECKING:  #306 (line in Coconut source)
    _Matcher = _coconut.TypeAliasType("_Matcher", '_coconut.typing.Union[NameMatcher[_coconut_typevar_A_1], Name, str]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #306 (line in Coconut source)
else:  #306 (line in Coconut source)
    _Matcher = _coconut_type_alias('_Matcher', '_coconut.typing.Union[NameMatcher[_coconut_typevar_A_1], Name, str]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #306 (line in Coconut source)



def matching(pred: _coconut.typing.Callable[[Name], bool]) -> NameMatcher[Name]:  #309 (line in Coconut source)
    """
    matching :: (Name -> Bool) -> NameMatcher Name
    """  #312 (line in Coconut source)
    return NameMatcher(lambda name: Just(name) if pred(name) else nothing)  #313 (line in Coconut source)


#: anyName :: NameMatcher Name
if not TYPE_CHECKING: _coconut_lazy_annotate_def(matching)  #309 (line in Coconut source)


anyName: NameMatcher[Name] = matching(const(True))  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def anyOf(names: _coconut.typing.Iterable[(_coconut.typing.Union[Name, str])]) -> NameMatcher[Name]:  #320 (line in Coconut source)
    """
    anyOf :: [Name] -> NameMatcher Name
    """  #323 (line in Coconut source)
    _coconut_where_wanted_0 = {*map(toName, names)}  #325 (line in Coconut source)


    return _coconut_tail_call_of(matching)(_coconut_complex_partial(_coconut_in, {1: (_coconut_where_wanted_0)}, 2, ()))  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyOf)  #320 (line in Coconut source)


if TYPE_CHECKING:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def _matcher(x: T.Any) -> NameMatcher[T.Any]:  #328 (line in Coconut source)

        if _coconut.isinstance(x, NameMatcher):  #330 (line in Coconut source)
            _coconut_case_x_1 = x  #330 (line in Coconut source)
            return _coconut_case_x_1  #330 (line in Coconut source)
        return matching(_coconut_complex_partial(_coconut.operator.eq, {1: toName(x)}, 2, ()))  #331 (line in Coconut source)


# Reading attributes:


else:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'NameMatcher[T.Any]'})  #328 (line in Coconut source)
    def _matcher(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #328 (line in Coconut source)
        if not _coconut_match_check_2:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #330 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_9, NameMatcher):  #330 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #330 (line in Coconut source)
                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                        _coconut_match_check_2 = True  #330 (line in Coconut source)
            if _coconut_match_check_2:  #330 (line in Coconut source)
                x = _coconut_match_set_name_x  #330 (line in Coconut source)

                return x  #330 (line in Coconut source)

        if not _coconut_match_check_2:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #331 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #331 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #331 (line in Coconut source)
                if not _coconut_match_kwargs:  #331 (line in Coconut source)
                    _coconut_match_check_2 = True  #331 (line in Coconut source)
            if _coconut_match_check_2:  #331 (line in Coconut source)
                x = _coconut_match_set_name_x  #331 (line in Coconut source)

                return _coconut_tail_call_of(matching)(_coconut_complex_partial(_coconut.operator.eq, {1: toName(x)}, 2, ()))  #331 (line in Coconut source)






        if _coconut_match_check_2 is False:  #328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _matcher', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #337 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #350 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #354 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #368 (line in Coconut source)
if TYPE_CHECKING:  #337 (line in Coconut source)
    class _coconut_data_fields_AttrParser(_coconut.typing.Tuple['_coconut.typing.Callable[[Attributes], Either[Exception, (_coconut.typing.Tuple[Attributes, _coconut_typevar_A_2])]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #337 (line in Coconut source)
        __match_args__ = ('runAttrParser',)  #337 (line in Coconut source)
        def __new__(cls,  #337 (line in Coconut source)
            runAttrParser: '_coconut.typing.Callable[[Attributes], Either[Exception, (_coconut.typing.Tuple[Attributes, _coconut_typevar_A_2])]]'):  #338 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #337 (line in Coconut source)
        @_coconut.property  #337 (line in Coconut source)
        def runAttrParser(self) -> '_coconut.typing.Callable[[Attributes], Either[Exception, (_coconut.typing.Tuple[Attributes, _coconut_typevar_A_2])]]':  #337 (line in Coconut source)
            raise _coconut.NotImplementedError()  #337 (line in Coconut source)
else:  #337 (line in Coconut source)
    class _coconut_data_fields_AttrParser(_coconut.NamedTuple("AttrParser", [("runAttrParser", '_coconut.typing.Callable[[Attributes], Either[Exception, (_coconut.typing.Tuple[Attributes, _coconut_typevar_A_2])]]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #337 (line in Coconut source)
        __slots__ = ()  #337 (line in Coconut source)
class AttrParser(_coconut_data_fields_AttrParser[_coconut_typevar_A_2],  #337 (line in Coconut source)
    Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #339 (line in Coconut source)
    """
    newtype AttrParser a
    -- a Monad and an Alternative that uses up attributes, in any order
    """  #343 (line in Coconut source)

    __slots__ = ()  #337 (line in Coconut source)
    _coconut_is_data = True  #337 (line in Coconut source)
    __match_args__ = ('runAttrParser',)  #337 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #337 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #337 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
    def __eq__(self, other):  #337 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #337 (line in Coconut source)
    def __hash__(self):  #337 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        runAttrParser: _coconut.typing.Callable[[Attributes], Either[Exception, (_coconut.typing.Tuple[Attributes, _coconut_typevar_A_2])]]  #337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #337 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runAttrParser,) = _coconut.data_field_getters(1)  #337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #337 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #337 (line in Coconut source)
        __iter_getitem__ = None  #337 (line in Coconut source)

    @staticmethod  #345 (line in Coconut source)
    def __pure__(x: T.Any) -> AttrParser[T.Any]:  #346 (line in Coconut source)
        return AttrParser(  #346 (line in Coconut source)
            lambda attributes: Right((attributes, x)))  #347 (line in Coconut source)


    @_coconut_tco  #350 (line in Coconut source)
    def __fmap__(self  #350 (line in Coconut source)
        , func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1]) -> AttrParser[_coconut_typevar_B_1]:  #351 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #350 (line in Coconut source)
            lambda x: AttrParser(lambda rest: Right((rest, func(x)))))  #351 (line in Coconut source)


    def __bind__(  #354 (line in Coconut source)
        self,  #358 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_2],  #359 (line in Coconut source)
        AttrParser[_coconut_typevar_B_2]]) -> AttrParser[_coconut_typevar_B_2]:  #357 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #354 (line in Coconut source)
            if TYPE_CHECKING:  #354 (line in Coconut source)
                attributes = _coconut.typing.cast(_coconut.typing.Any, None)  #354 (line in Coconut source)
            else:  #354 (line in Coconut source)
                try: attributes = _coconut_lambda_locals_0['attributes'] if 'attributes' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #354 (line in Coconut source)
                except _coconut.NameError: pass  #354 (line in Coconut source)
            @_coconut_tco  #354 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #354 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)
                if TYPE_CHECKING:  #354 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #354 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #354 (line in Coconut source)
                    rest = _coconut.unmatched  #359 (line in Coconut source)
                    x = _coconut.unmatched  #359 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #354 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #354 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #354 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((rest, x))', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #354 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #354 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((rest, x))', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_11[0]  #354 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11[1]  #354 (line in Coconut source)
                if _coconut_match_kwargs:  #354 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((rest, x))', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #354 (line in Coconut source)
                x = _coconut_match_set_name_x  #354 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #354 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((rest, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #354 (line in Coconut source)
                return _coconut_tail_call_of(_attr_parser(func(x)).runAttrParser)(rest)  #359 (line in Coconut source)

            return _coconut_lambda_0  #354 (line in Coconut source)
        return AttrParser(lambda attributes:  #357 (line in Coconut source)
            ((bind)(  #359 (line in Coconut source)
            self.runAttrParser(attributes), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: attributes, )))))))  #358 (line in Coconut source)


    @staticmethod  #362 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    def __empty__() -> AttrParser[T.Any]:  #363 (line in Coconut source)
        return _coconut_tail_call_of(_attr_error)(XmlException("AttrParser.empty"))  #363 (line in Coconut source)


    @staticmethod  #365 (line in Coconut source)
    @_coconut_tco  #366 (line in Coconut source)
    def __throwM__(err: Exception) -> AttrParser[T.Any]:  #366 (line in Coconut source)
        return _coconut_tail_call_of(_attr_error)(err)  #366 (line in Coconut source)


    def __alt__(self, other: AttrParser[_coconut_typevar_B_3]) -> AttrParser[_coconut.Union[_coconut_typevar_A_2, _coconut_typevar_B_3]]:  #368 (line in Coconut source)
        @_coconut_tco  #369 (line in Coconut source)
        def first(attributes: Attributes) -> Either[Exception, (_coconut.typing.Tuple[Attributes, T.Any])]:  #369 (line in Coconut source)
            found = self.runAttrParser(attributes)  #370 (line in Coconut source)
            if (isinstance)(found, Right):  #373 (line in Coconut source)
                return found  #373 (line in Coconut source)
            return _coconut_tail_call_of(_attr_parser(other).runAttrParser)(attributes)  #374 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(first, None, lambda: {"Attributes": lambda: Attributes, "Either": lambda: Either, "Exception": lambda: Exception, "_coconut": lambda: _coconut, "T": lambda: T})  #369 (line in Coconut source)


        return AttrParser(first)  #377 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runAttrParser',))  #377 (line in Coconut source)

def _attr_error(err: Exception) -> AttrParser[T.Any]:  #380 (line in Coconut source)
    return AttrParser(lambda _: Left(err))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attr_error)  #380 (line in Coconut source)


if TYPE_CHECKING:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    def _attr_parser(p: T.Any) -> AttrParser[T.Any]:  #383 (line in Coconut source)
        """An AttrParser from one, or from a pure."""  #383 (line in Coconut source)

        if _coconut.isinstance(p, AttrParser):  #386 (line in Coconut source)
            _coconut_case_p_0 = p  #386 (line in Coconut source)
            return _coconut_case_p_0  #386 (line in Coconut source)
        return asTypeOf(p, _no_attr)  #387 (line in Coconut source)


else:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'AttrParser[T.Any]'})  #383 (line in Coconut source)
    def _attr_parser(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #383 (line in Coconut source)
        """An AttrParser from one, or from a pure."""  #383 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #383 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #383 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #383 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #383 (line in Coconut source)
        if not _coconut_match_check_3:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #386 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #386 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, AttrParser):  #386 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_12  #386 (line in Coconut source)
                    if not _coconut_match_kwargs:  #386 (line in Coconut source)
                        _coconut_match_check_3 = True  #386 (line in Coconut source)
            if _coconut_match_check_3:  #386 (line in Coconut source)
                p = _coconut_match_set_name_p  #386 (line in Coconut source)

                return p  #386 (line in Coconut source)

        if not _coconut_match_check_3:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #387 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_13  #387 (line in Coconut source)
                if not _coconut_match_kwargs:  #387 (line in Coconut source)
                    _coconut_match_check_3 = True  #387 (line in Coconut source)
            if _coconut_match_check_3:  #387 (line in Coconut source)
                p = _coconut_match_set_name_p  #387 (line in Coconut source)

                return _coconut_tail_call_of(asTypeOf)(p, _no_attr)  #387 (line in Coconut source)



        if _coconut_match_check_3 is False:  #383 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _attr_parser', _coconut_match_args, _coconut_match_kwargs)  #383 (line in Coconut source)




_no_attr: AttrParser[Unit] = AttrParser.__pure__(())  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #393 (line in Coconut source)

def optionalAttrRaw(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])], Maybe[_coconut_typevar_B_4]]) -> AttrParser[Maybe[_coconut_typevar_B_4]]:  #393 (line in Coconut source)
    """
    optionalAttrRaw :: ((Name, [Content]) -> Maybe b) -> AttrParser (Maybe b)
    -- uses up the first attribute that func gives a Just for
    """  #397 (line in Coconut source)
    return AttrParser(lambda attributes: Right(_first_found(func, attributes, 0)))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalAttrRaw)  #393 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def _first_found(  #401 (line in Coconut source)
    func: _coconut.typing.Callable[[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])], Maybe[T.Any]],  #402 (line in Coconut source)
    attributes: Attributes,  #403 (line in Coconut source)
    i: int) -> (  #404 (line in Coconut source)
    _coconut.typing.Tuple[Attributes, Maybe[T.Any]]):  #405 (line in Coconut source)
    while True:  #401 (line in Coconut source)
        if i == len(attributes):  #406 (line in Coconut source)
            return (attributes, nothing)  #407 (line in Coconut source)
        found = func(attributes[i])  #408 (line in Coconut source)
        if (isinstance)(found, Just):  #409 (line in Coconut source)
            return ([*attributes[:i], *attributes[i + 1:]], found)  #410 (line in Coconut source)
        try:  #411 (line in Coconut source)
            _coconut_tre_check_0 = _first_found is _coconut_recursive_func_0  #411 (line in Coconut source)
        except _coconut.NameError:  #411 (line in Coconut source)
            _coconut_tre_check_0 = False  #411 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #411 (line in Coconut source)
            (func, attributes, i,) = (func, attributes, i + 1,)  #411 (line in Coconut source)
            continue  #411 (line in Coconut source)
        else:  #411 (line in Coconut source)
            return _coconut_tail_call_of(_first_found)(func, attributes, i + 1)  #411 (line in Coconut source)
        return None  #401 (line in Coconut source)


_coconut_recursive_func_0 = _first_found  #401 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_found)  #401 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def requireAttrRaw(msg: str, func: _coconut.typing.Callable[[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])], Maybe[_coconut_typevar_B_5]]) -> AttrParser[_coconut_typevar_B_5]:  #414 (line in Coconut source)
    """
    requireAttrRaw :: String -> ((Name, [Content]) -> Maybe b) -> AttrParser b
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of((bind))(optionalAttrRaw(func), _coconut_partial(maybe,  #418 (line in Coconut source)
        _attr_error(MissingAttribute(msg)), AttrParser.__pure__))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requireAttrRaw)  #414 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def attr(name: _coconut.typing.Union[Name, str]) -> AttrParser[Maybe[str]]:  #423 (line in Coconut source)
    """
    attr :: Name -> AttrParser (Maybe Text)
    """  #426 (line in Coconut source)
    if TYPE_CHECKING:  #427 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(Just(_flat(value)) if key == name else nothing) for [key, value] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #427 (line in Coconut source)
    else:  #427 (line in Coconut source)
        @_coconut_tco  #427 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #427 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #427 (line in Coconut source)
            if TYPE_CHECKING:  #427 (line in Coconut source)
                _coconut_match_set_name_key = _coconut.unmatched  #427 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #427 (line in Coconut source)
                key = _coconut.unmatched  #427 (line in Coconut source)
                value = _coconut.unmatched  #427 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #427 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #427 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #427 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((key, value))', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_args[0]  #427 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #427 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((key, value))', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_14[0]  #427 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_14[1]  #427 (line in Coconut source)
            if _coconut_match_kwargs:  #427 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((key, value))', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)
            key = _coconut_match_set_name_key  #427 (line in Coconut source)
            value = _coconut_match_set_name_value  #427 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #427 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((key, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #427 (line in Coconut source)
            if key == name:  #427 (line in Coconut source)
                return _coconut_tail_call_of(Just)(_flat(value))  #427 (line in Coconut source)
            return nothing  #427 (line in Coconut source)

    return _coconut_tail_call_of(optionalAttrRaw)(((lambda _coconut_lambda_arg_0: ([(Just(_flat(value)) if key == name else nothing) for [key, value] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attr)  #423 (line in Coconut source)


optionalAttr = attr  #430 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def requireAttr(name: _coconut.typing.Union[Name, str]) -> AttrParser[str]:  #433 (line in Coconut source)
    """
    requireAttr :: Name -> AttrParser Text
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of((bind))(attr(name), _coconut_partial(maybe,  #437 (line in Coconut source)
        _attr_error(XmlException(f"Missing attribute: {toName(name).clark}")),  #438 (line in Coconut source)
        AttrParser.__pure__))  #439 (line in Coconut source)


#: ignoreAttrs :: AttrParser ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(requireAttr)  #433 (line in Coconut source)


ignoreAttrs: AttrParser[Unit] = AttrParser(lambda _: Right(([], ())))  #444 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #444 (line in Coconut source)


# Reading elements:


if TYPE_CHECKING:  #450 (line in Coconut source)
    def _is_whitespace(event: Event) -> bool:  #450 (line in Coconut source)
        """Whether an event isn't part of what an element has in it."""  #450 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #455 (line in Coconut source)
        if (isinstance)(event, (EventBeginElement, EventEndElement)):  #453 (line in Coconut source)
            return False  #453 (line in Coconut source)
        if (_coconut.isinstance(event, EventContent) or _coconut.isinstance(event, EventCDATA)) and _coconut.bool():  #454 (line in Coconut source)
            text = _coconut_sentinel  #454 (line in Coconut source)
            return not text.strip()  #454 (line in Coconut source)
        if _coconut.isinstance(event, EventContent):  #455 (line in Coconut source)
            return False  #455 (line in Coconut source)
        return True  #456 (line in Coconut source)


else:  #450 (line in Coconut source)
    @_coconut_match_params('0 event', {"event": 'Event', "return": 'bool'})  #450 (line in Coconut source)
    def _is_whitespace(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #450 (line in Coconut source)
        """Whether an event isn't part of what an element has in it."""  #450 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #450 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #450 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #450 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #450 (line in Coconut source)
        if not TYPE_CHECKING:  #450 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_sentinel  #450 (line in Coconut source)
        if not _coconut_match_check_4:  #453 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #453 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("event" in _coconut_match_kwargs)):  #453 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("event")  #453 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_16  #453 (line in Coconut source)
                if not _coconut_match_kwargs:  #453 (line in Coconut source)
                    _coconut_match_check_4 = True  #453 (line in Coconut source)
            if _coconut_match_check_4:  #453 (line in Coconut source)
                event = _coconut_match_set_name_event  #453 (line in Coconut source)
                if (isinstance)(event, (EventBeginElement, EventEndElement)):  #453 (line in Coconut source)

                    return False  #453 (line in Coconut source)
                else:  #453 (line in Coconut source)
                    _coconut_match_check_4 = False  #453 (line in Coconut source)

        if not _coconut_match_check_4:  #454 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #454 (line in Coconut source)
            if _coconut_match_args_len == 1:  #454 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #454 (line in Coconut source)
                if not _coconut_match_kwargs:  #454 (line in Coconut source)
                    _coconut_match_check_4 = True  #454 (line in Coconut source)
            if _coconut_match_check_4:  #454 (line in Coconut source)
                _coconut_match_check_4 = False  #454 (line in Coconut source)
                if not _coconut_match_check_4:  #454 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, EventContent if TYPE_CHECKING or _coconut_type(EventContent) is _coconut_type else _coconut_checkable(EventContent)):  #454 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_17, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #454 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_15[0]  #454 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_18, ContentText if TYPE_CHECKING or _coconut_type(ContentText) is _coconut_type else _coconut_checkable(ContentText)):  #454 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
                                if _coconut_match_temp_19 is not None:  #454 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_19[0]  #454 (line in Coconut source)
                                    _coconut_match_check_4 = True  #454 (line in Coconut source)
                    if _coconut_match_check_4:  #454 (line in Coconut source)
                        text = _coconut_match_set_name_text  #454 (line in Coconut source)

                if not _coconut_match_check_4:  #454 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_17  #454 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, EventCDATA if TYPE_CHECKING or _coconut_type(EventCDATA) is _coconut_type else _coconut_checkable(EventCDATA)):  #454 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #454 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_21[0]  #454 (line in Coconut source)
                            _coconut_match_check_4 = True  #454 (line in Coconut source)
                    if _coconut_match_check_4:  #454 (line in Coconut source)
                        text = _coconut_match_set_name_text  #454 (line in Coconut source)

            if _coconut_match_check_4:  #454 (line in Coconut source)

                return not text.strip()  #454 (line in Coconut source)

        if not _coconut_match_check_4:  #455 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #455 (line in Coconut source)
            if _coconut_match_args_len == 1:  #455 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #455 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_15 is _coconut_match_temp_22 or _coconut.isinstance(_coconut_match_temp_22, EventContent if TYPE_CHECKING or _coconut_type(EventContent) is _coconut_type else _coconut_checkable(EventContent))):  #455 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, EventContent, 'EventContent', 1) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #455 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #455 (line in Coconut source)
                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                            _coconut_match_check_4 = True  #455 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #455 (line in Coconut source)
                        _coconut_match_check_4 = None  #455 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, EventContent, 'EventContent', 1, ())  #455 (line in Coconut source)
            if _coconut_match_check_4:  #455 (line in Coconut source)

                return False  #455 (line in Coconut source)

        if not _coconut_match_check_4:  #456 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #456 (line in Coconut source)
            if _coconut_match_args_len == 1:  #456 (line in Coconut source)
                if not _coconut_match_kwargs:  #456 (line in Coconut source)
                    _coconut_match_check_4 = True  #456 (line in Coconut source)
            if _coconut_match_check_4:  #456 (line in Coconut source)

                return True  #456 (line in Coconut source)



        if not _coconut_match_check_4:  #450 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_whitespace', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #450 (line in Coconut source)




@do  #459 (line in Coconut source)
@_coconut_lazy_annotated  #460 (line in Coconut source)
async def _next_event(skipped: T.Any) -> ConduitT[Event, T.Any, (_coconut.typing.Tuple[Maybe[Event], T.Any])]:  #460 (line in Coconut source)
    """The next event that isn't whitespace, and everything that was read for it, last first."""  #461 (line in Coconut source)
    _coconut_case_match_to_0 = await await_  #462 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #463 (line in Coconut source)
    if TYPE_CHECKING:  #463 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #463 (line in Coconut source)
        _coconut_match_set_name_event = _coconut.unmatched  #463 (line in Coconut source)
        event = _coconut.unmatched  #463 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #463 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #463 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #463 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_match_temp_24[0]  #463 (line in Coconut source)
            _coconut_case_match_check_0 = True  #463 (line in Coconut source)
    if _coconut_case_match_check_0:  #463 (line in Coconut source)
        event = _coconut_match_set_name_event  #463 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #463 (line in Coconut source)
        return (  #464 (line in Coconut source)
            _next_event((event, skipped))  #465 (line in Coconut source)
            if _is_whitespace(event)  #466 (line in Coconut source)
            else pure((Just(event), (event, skipped))))  #467 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #469 (line in Coconut source)
        if TYPE_CHECKING:  #469 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #469 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #469 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #469 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #469 (line in Coconut source)
                _coconut_case_match_check_0 = True  #469 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #469 (line in Coconut source)
            return pure((nothing, skipped))  #470 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #462 (line in Coconut source)
        if TYPE_CHECKING:  #462 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #462 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #462 (line in Coconut source)
                _coconut.match_already_handled()  #462 (line in Coconut source)
            else:  #462 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #462 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #462 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def _put_back(events: T.Any) -> ConduitT[Event, T.Any, Unit]:  #473 (line in Coconut source)
    """Puts back what _next_event read."""  #474 (line in Coconut source)
    if events:  #475 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(leftover(events[0]), _put_back(events[1]))  #475 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_back)  #473 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def _parsed_attributes(  #478 (line in Coconut source)
    parser: AttrParser[T.Any],  #479 (line in Coconut source)
    attributes: Attributes  #480 (line in Coconut source)
    ) -> Maybe[T.Any]:  #481 (line in Coconut source)
    _coconut_case_match_to_1 = parser.runAttrParser(attributes)  #482 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #483 (line in Coconut source)
    if TYPE_CHECKING:  #483 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #483 (line in Coconut source)
        x = _coconut.unmatched  #483 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #483 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #483 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_temp_26[0]  #483 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 2):  #483 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_temp_27[0]  #483 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27[1]  #483 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 0):  #483 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #483 (line in Coconut source)
    if _coconut_case_match_check_1:  #483 (line in Coconut source)
        x = _coconut_match_set_name_x  #483 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #483 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right(([], x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #483 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #483 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #483 (line in Coconut source)
    return nothing  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_attributes)  #478 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #488 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #488 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #488 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #488 (line in Coconut source)

@do  #487 (line in Coconut source)
@_coconut_lazy_annotated  #488 (line in Coconut source)
async def tag(  #488 (line in Coconut source)
    matcher: _Matcher[_coconut_typevar_A_3],  #489 (line in Coconut source)
    parser: _coconut.typing.Callable[[_coconut_typevar_A_3], AttrParser[_coconut_typevar_B_6]],  #490 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_6], ConduitT[Event, _coconut_typevar_O_0, _coconut_typevar_R_0]]  #491 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_0, Maybe[_coconut_typevar_R_0]]:  #492 (line in Coconut source)
    """
    tag :: MonadThrow m => NameMatcher a -> (a -> AttrParser b) -> (b -> ConduitT Event o m c) -> ConduitT Event o m (Maybe c)
    -- an element with some name, whose attributes are all used up by parser
    --  (which is given what the matcher gave), and whose content is what
    --  func's conduit reads. Whitespace and comments before it and at its
    --  end are skipped.
    """  #499 (line in Coconut source)
    event, read = await _next_event(())  #500 (line in Coconut source)
    _coconut_case_match_to_2 = event  #501 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #502 (line in Coconut source)
    if TYPE_CHECKING:  #502 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #502 (line in Coconut source)
        _coconut_match_set_name_attributes = _coconut.unmatched  #502 (line in Coconut source)
        name = _coconut.unmatched  #502 (line in Coconut source)
        attributes = _coconut.unmatched  #502 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #502 (line in Coconut source)
        _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
        if _coconut_match_temp_29 is not None:  #502 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_temp_29[0]  #502 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_30, EventBeginElement if TYPE_CHECKING or _coconut_type(EventBeginElement) is _coconut_type else _coconut_checkable(EventBeginElement)):  #502 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #502 (line in Coconut source)
                if _coconut_match_temp_31 is not None:  #502 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_31[0]  #502 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_31[1]  #502 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #502 (line in Coconut source)
    if _coconut_case_match_check_2:  #502 (line in Coconut source)
        name = _coconut_match_set_name_name  #502 (line in Coconut source)
        attributes = _coconut_match_set_name_attributes  #502 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #502 (line in Coconut source)
        if TYPE_CHECKING:  #502 (line in Coconut source)
            assert _coconut.isinstance(event, Just)  #502 (line in Coconut source)
        wanted = (bind)(_matcher(matcher).runNameMatcher(name),  #503 (line in Coconut source)
            (lambda x: _parsed_attributes(_attr_parser(parser(x)), attributes)))  #504 (line in Coconut source)
        _coconut_case_match_to_3 = wanted  #506 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #507 (line in Coconut source)
        if TYPE_CHECKING:  #507 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #507 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #507 (line in Coconut source)
            x = _coconut.unmatched  #507 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #507 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #507 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #507 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32[0]  #507 (line in Coconut source)
                _coconut_case_match_check_3 = True  #507 (line in Coconut source)
        if _coconut_case_match_check_3:  #507 (line in Coconut source)
            x = _coconut_match_set_name_x  #507 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #507 (line in Coconut source)
            result = await func(x)  #508 (line in Coconut source)
            end, _ = await _next_event(())  #509 (line in Coconut source)
            return (  #510 (line in Coconut source)
                pure(Just(result))  #511 (line in Coconut source)
                if end == Just(EventEndElement(name))  #512 (line in Coconut source)
                else throwM(InvalidEndElement(name, end)))  #513 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #515 (line in Coconut source)
            if TYPE_CHECKING:  #515 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #515 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #515 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #515 (line in Coconut source)
                if _coconut_match_temp_33 is not None:  #515 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #515 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #515 (line in Coconut source)
                return (seqM)(_put_back(read), pure(nothing))  #516 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #506 (line in Coconut source)
            if TYPE_CHECKING:  #506 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #506 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #506 (line in Coconut source)
                    _coconut.match_already_handled()  #506 (line in Coconut source)
                else:  #506 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_3)  #506 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #506 (line in Coconut source)
                assert not _coconut.isinstance(wanted, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #506 (line in Coconut source)

    else:  #517 (line in Coconut source)
        return (seqM)(_put_back(read), pure(nothing))  #518 (line in Coconut source)



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #521 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #521 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #521 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #521 (line in Coconut source)

@_coconut_tco  #528 (line in Coconut source)
def tag_(  #521 (line in Coconut source)
    matcher: _Matcher[_coconut_typevar_A_4],  #522 (line in Coconut source)
    parser: AttrParser[_coconut_typevar_B_7],  #523 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_7], ConduitT[Event, _coconut_typevar_O_1, _coconut_typevar_R_1]]  #524 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_1, Maybe[_coconut_typevar_R_1]]:  #525 (line in Coconut source)
    """
    tag' :: MonadThrow m => NameMatcher a -> AttrParser b -> (b -> ConduitT Event o m c) -> ConduitT Event o m (Maybe c)
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(tag)(matcher, const(parser), func)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tag_)  #521 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #532 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #532 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #532 (line in Coconut source)

@_coconut_tco  #539 (line in Coconut source)
def tagNoAttr(  #532 (line in Coconut source)
    matcher: _Matcher[_coconut_typevar_A_5],  #533 (line in Coconut source)
    inside: ConduitT[Event, _coconut_typevar_O_2, _coconut_typevar_R_2]  #534 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_2, Maybe[_coconut_typevar_R_2]]:  #535 (line in Coconut source)
    """
    tagNoAttr :: MonadThrow m => NameMatcher a -> ConduitT Event o m b -> ConduitT Event o m (Maybe b)
    -- an element without any attributes
    """  #539 (line in Coconut source)
    return _coconut_tail_call_of(tag_)(matcher, _no_attr, const(inside))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagNoAttr)  #532 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #543 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #543 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #543 (line in Coconut source)

@_coconut_tco  #549 (line in Coconut source)
def tagIgnoreAttrs(  #543 (line in Coconut source)
    matcher: _Matcher[_coconut_typevar_A_6],  #544 (line in Coconut source)
    inside: ConduitT[Event, _coconut_typevar_O_3, _coconut_typevar_R_3]  #545 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_3, Maybe[_coconut_typevar_R_3]]:  #546 (line in Coconut source)
    """
    tagIgnoreAttrs :: MonadThrow m => NameMatcher a -> ConduitT Event o m b -> ConduitT Event o m (Maybe b)
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(tag_)(matcher, ignoreAttrs, const(inside))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagIgnoreAttrs)  #543 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def ignoreEmptyTag(matcher: _Matcher[T.Any]) -> ConduitT[Event, T.Any, Maybe[Unit]]:  #553 (line in Coconut source)
    """
    ignoreEmptyTag :: MonadThrow m => NameMatcher a -> ConduitT Event o m (Maybe ())
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(tagIgnoreAttrs)(matcher, pure(()))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreEmptyTag)  #553 (line in Coconut source)


if TYPE_CHECKING:  #560 (line in Coconut source)
    def _text_of(event: Event) -> _coconut.typing.Optional[str]:  #560 (line in Coconut source)
        """An event's text, or None if there's no more text here. Raises an InvalidEntity."""  #560 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #563 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #563 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #566 (line in Coconut source)
        if _coconut.isinstance(event, EventContent) and _coconut.bool():  #563 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventContent)(event))[0]  #563 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ContentText)  #563 (line in Coconut source)
            _coconut_case_text_0 = _coconut.data_fields_tuple(_coconut.fields_of(ContentText)(_coconut_case_item_0))[0]  #563 (line in Coconut source)
            return _coconut_case_text_0  #563 (line in Coconut source)
        if _coconut.isinstance(event, EventContent) and _coconut.bool():  #564 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(EventContent)(event))[0]  #564 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, ContentEntity)  #564 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(ContentEntity)(_coconut_case_item_1))[0]  #564 (line in Coconut source)
            _coconut_case_event_0 = event  #564 (line in Coconut source)
            raise InvalidEntity(f"Unknown entity: {name!r}", Just(_coconut_case_event_0))  #565 (line in Coconut source)
        if _coconut.isinstance(event, EventCDATA):  #566 (line in Coconut source)
            _coconut_case_text_1 = _coconut_sentinel  #566 (line in Coconut source)
            return _coconut_case_text_1  #566 (line in Coconut source)
        _coconut_case_event_1 = _coconut_sentinel  #567 (line in Coconut source)
        if (isinstance)(_coconut_case_event_1, (EventBeginElement, EventEndElement)):  #567 (line in Coconut source)
            return None  #567 (line in Coconut source)
        return ""  #568 (line in Coconut source)


else:  #560 (line in Coconut source)
    @_coconut_match_params('0 event', {"event": 'Event', "return": '_coconut.typing.Optional[str]'})  #560 (line in Coconut source)
    def _text_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #560 (line in Coconut source)
        """An event's text, or None if there's no more text here. Raises an InvalidEntity."""  #560 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #560 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #560 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #560 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #560 (line in Coconut source)
        if not _coconut_match_check_5:  #563 (line in Coconut source)
            if _coconut_match_args_len == 1:  #563 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #563 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, EventContent if TYPE_CHECKING or _coconut_type(EventContent) is _coconut_type else _coconut_checkable(EventContent)):  #563 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #563 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #563 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #563 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_36, ContentText if TYPE_CHECKING or _coconut_type(ContentText) is _coconut_type else _coconut_checkable(ContentText)):  #563 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #563 (line in Coconut source)
                            if _coconut_match_temp_37 is not None:  #563 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_37[0]  #563 (line in Coconut source)
                                if not _coconut_match_kwargs:  #563 (line in Coconut source)
                                    _coconut_match_check_5 = True  #563 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #563 (line in Coconut source)
                                _coconut_match_check_5 = None  #563 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_36, ContentText, 'ContentText', 1, ())  #563 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #563 (line in Coconut source)
                        _coconut_match_check_5 = None  #563 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_34, EventContent, 'EventContent', 1, ())  #563 (line in Coconut source)
            if _coconut_match_check_5:  #563 (line in Coconut source)
                text = _coconut_match_set_name_text  #563 (line in Coconut source)

                return text  #563 (line in Coconut source)

        if not _coconut_match_check_5:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #564 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("event" in _coconut_match_kwargs)):  #564 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("event")  #564 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, EventContent if TYPE_CHECKING or _coconut_type(EventContent) is _coconut_type else _coconut_checkable(EventContent)):  #564 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_38  #564 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #564 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #564 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_40, ContentEntity if TYPE_CHECKING or _coconut_type(ContentEntity) is _coconut_type else _coconut_checkable(ContentEntity)):  #564 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
                            if _coconut_match_temp_41 is not None:  #564 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_41[0]  #564 (line in Coconut source)
                                if not _coconut_match_kwargs:  #564 (line in Coconut source)
                                    _coconut_match_check_5 = True  #564 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #564 (line in Coconut source)
                                _coconut_match_check_5 = None  #564 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_40, ContentEntity, 'ContentEntity', 1, ())  #564 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #564 (line in Coconut source)
                        _coconut_match_check_5 = None  #564 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_38, EventContent, 'EventContent', 1, ())  #564 (line in Coconut source)
            if _coconut_match_check_5:  #564 (line in Coconut source)
                event = _coconut_match_set_name_event  #564 (line in Coconut source)
                name = _coconut_match_set_name_name  #564 (line in Coconut source)

                raise InvalidEntity(f"Unknown entity: {name!r}", Just(event))  #565 (line in Coconut source)

        if not _coconut_match_check_5:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #566 (line in Coconut source)
            if _coconut_match_args_len == 1:  #566 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #566 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, EventCDATA if TYPE_CHECKING or _coconut_type(EventCDATA) is _coconut_type else _coconut_checkable(EventCDATA)):  #566 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #566 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #566 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_43[0]  #566 (line in Coconut source)
                        if not _coconut_match_kwargs:  #566 (line in Coconut source)
                            _coconut_match_check_5 = True  #566 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #566 (line in Coconut source)
                        _coconut_match_check_5 = None  #566 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_42, EventCDATA, 'EventCDATA', 1, ())  #566 (line in Coconut source)
            if _coconut_match_check_5:  #566 (line in Coconut source)
                text = _coconut_match_set_name_text  #566 (line in Coconut source)

                return text  #566 (line in Coconut source)

        if not _coconut_match_check_5:  #567 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #567 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("event" in _coconut_match_kwargs)):  #567 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("event")  #567 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_44  #567 (line in Coconut source)
                if not _coconut_match_kwargs:  #567 (line in Coconut source)
                    _coconut_match_check_5 = True  #567 (line in Coconut source)
            if _coconut_match_check_5:  #567 (line in Coconut source)
                event = _coconut_match_set_name_event  #567 (line in Coconut source)
                if (isinstance)(event, (EventBeginElement, EventEndElement)):  #567 (line in Coconut source)

                    return None  #567 (line in Coconut source)
                else:  #567 (line in Coconut source)
                    _coconut_match_check_5 = False  #567 (line in Coconut source)

        if not _coconut_match_check_5:  #568 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #568 (line in Coconut source)
            if _coconut_match_args_len == 1:  #568 (line in Coconut source)
                if not _coconut_match_kwargs:  #568 (line in Coconut source)
                    _coconut_match_check_5 = True  #568 (line in Coconut source)
            if _coconut_match_check_5:  #568 (line in Coconut source)

                return ""  #568 (line in Coconut source)



        if not _coconut_match_check_5:  #560 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #560 (line in Coconut source)




@do  #571 (line in Coconut source)
@_coconut_lazy_annotated  #572 (line in Coconut source)
async def _text_after(before: T.Any) -> ConduitT[Event, T.Any, Maybe[str]]:  #572 (line in Coconut source)
    """All the text here. (Comments in it are skipped, but only text makes it a Just.)"""  #573 (line in Coconut source)
    _coconut_case_match_to_4 = await await_  #574 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #575 (line in Coconut source)
    if TYPE_CHECKING:  #575 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #575 (line in Coconut source)
        _coconut_match_set_name_event = _coconut.unmatched  #575 (line in Coconut source)
        event = _coconut.unmatched  #575 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #575 (line in Coconut source)
        _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #575 (line in Coconut source)
        if _coconut_match_temp_45 is not None:  #575 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_match_temp_45[0]  #575 (line in Coconut source)
            _coconut_case_match_check_4 = True  #575 (line in Coconut source)
    if _coconut_case_match_check_4:  #575 (line in Coconut source)
        event = _coconut_match_set_name_event  #575 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #575 (line in Coconut source)
        text = _text_of(event)  #576 (line in Coconut source)
        if text is None:  #577 (line in Coconut source)
            return (seqM)(leftover(event), pure(_joined(before)))  #578 (line in Coconut source)
        return _text_after(  #579 (line in Coconut source)
            (text, before)  #580 (line in Coconut source)
            if (isinstance)(event, (EventContent, EventCDATA))  #581 (line in Coconut source)
            else before)  #582 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #584 (line in Coconut source)
        if TYPE_CHECKING:  #584 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #584 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #584 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #584 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #584 (line in Coconut source)
                _coconut_case_match_check_4 = True  #584 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #584 (line in Coconut source)
            return pure(_joined(before))  #585 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #574 (line in Coconut source)
        if TYPE_CHECKING:  #574 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #574 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #574 (line in Coconut source)
                _coconut.match_already_handled()  #574 (line in Coconut source)
            else:  #574 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #574 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #574 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def _joined(linked: T.Any) -> Maybe[str]:  #588 (line in Coconut source)
    if linked:  #590 (line in Coconut source)
        return _coconut_tail_call_of(Just)("".join(list(unfold(lambda cell: cell or None, linked))[::-1]))  #589 (line in Coconut source)
    return nothing  #591 (line in Coconut source)


#: contentMaybe :: MonadThrow m => ConduitT Event o m (Maybe Text)
#: -- the text up to the next element or the end of this one, if there's any
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #588 (line in Coconut source)


contentMaybe: ConduitT[Event, T.Any, Maybe[str]] = _text_after(())  #597 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #597 (line in Coconut source)

#: content :: MonadThrow m => ConduitT Event o m Text
#: -- the same, or "" if there isn't any
content: ConduitT[Event, T.Any, str] = fmap(_coconut_partial(maybe, "", ident), contentMaybe)  #601 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #601 (line in Coconut source)


# Trying things:


_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #608 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #608 (line in Coconut source)

@do  #607 (line in Coconut source)
@_coconut_lazy_annotated  #608 (line in Coconut source)
async def orE(  #608 (line in Coconut source)
    first: ConduitT[Event, _coconut_typevar_O_4, Maybe[_coconut_typevar_A_7]],  #609 (line in Coconut source)
    second: ConduitT[Event, _coconut_typevar_O_4, Maybe[_coconut_typevar_A_7]]  #610 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_4, Maybe[_coconut_typevar_A_7]]:  #611 (line in Coconut source)
    """
    orE :: Monad m => ConduitT Event o m (Maybe a) -> ConduitT Event o m (Maybe a) -> ConduitT Event o m (Maybe a)
    -- the second is only for when the first gives Nothing
    """  #615 (line in Coconut source)
    found = await first  #616 (line in Coconut source)
    return pure(found) if (isinstance)(found, Just) else second  #617 (line in Coconut source)



_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #620 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #620 (line in Coconut source)

@_coconut_tco  #626 (line in Coconut source)
def choose(  #620 (line in Coconut source)
    parsers: _coconut.typing.Sequence[ConduitT[Event, _coconut_typevar_O_5, Maybe[_coconut_typevar_A_8]]]  #621 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_5, Maybe[_coconut_typevar_A_8]]:  #622 (line in Coconut source)
    """
    choose :: Monad m => [ConduitT Event o m (Maybe a)] -> ConduitT Event o m (Maybe a)
    -- the first one that doesn't give Nothing
    """  #626 (line in Coconut source)
    if parsers:  #627 (line in Coconut source)
        return _coconut_tail_call_of(orE)(parsers[0], choose(parsers[1:]))  #627 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #620 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def force(msg: str, m: T.Any) -> T.Any:  #630 (line in Coconut source)
    """
    force :: MonadThrow m => String -> m (Maybe a) -> m a
    -- throws an XmlException with a message instead of giving Nothing
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, _coconut_partial(maybe, throwM(XmlException(msg)), pure))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(force)  #630 (line in Coconut source)


_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #638 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #638 (line in Coconut source)

@_coconut_tco  #642 (line in Coconut source)
def many(parser: ConduitT[Event, _coconut_typevar_O_6, Maybe[_coconut_typevar_A_9]]) -> ConduitT[Event, _coconut_typevar_O_6, T.List[_coconut_typevar_A_9]]:  #638 (line in Coconut source)
    """
    many :: Monad m => ConduitT Event o m (Maybe a) -> ConduitT Event o m [a]
    -- as many as there are
    """  #642 (line in Coconut source)
    return _coconut_tail_call_of(manyIgnore)(parser, pure(nothing))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #638 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def many_(parser: ConduitT[Event, T.Any, Maybe[T.Any]]) -> ConduitT[Event, T.Any, Unit]:  #646 (line in Coconut source)
    """
    many_ :: MonadThrow m => ConduitT Event o m (Maybe a) -> ConduitT Event o m ()
    """  #649 (line in Coconut source)
    return _coconut_tail_call_of((bind))(parser, _coconut_lambda_partial(maybe, pure(()), lambda _: many_(parser)))  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many_)  #646 (line in Coconut source)


_coconut_typevar_O_7 = _coconut.typing.TypeVar("_coconut_typevar_O_7", infer_variance=True)  #653 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #653 (line in Coconut source)

@_coconut_tco  #660 (line in Coconut source)
def manyIgnore(  #653 (line in Coconut source)
    parser: ConduitT[Event, _coconut_typevar_O_7, Maybe[_coconut_typevar_A_10]],  #654 (line in Coconut source)
    ignored: ConduitT[Event, _coconut_typevar_O_7, Maybe[T.Any]]  #655 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_7, T.List[_coconut_typevar_A_10]]:  #656 (line in Coconut source)
    """
    manyIgnore :: Monad m => ConduitT Event o m (Maybe a) -> ConduitT Event o m (Maybe b) -> ConduitT Event o m [a]
    -- as many as there are, skipping what the second one reads
    """  #660 (line in Coconut source)
    return _coconut_tail_call_of(_many_ignoring)(parser, ignored, ())  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyIgnore)  #653 (line in Coconut source)


@do  #664 (line in Coconut source)
@_coconut_lazy_annotated  #665 (line in Coconut source)
async def _many_ignoring(  #665 (line in Coconut source)
    parser: T.Any,  #666 (line in Coconut source)
    ignored: T.Any,  #667 (line in Coconut source)
    found: T.Any  #668 (line in Coconut source)
    ) -> ConduitT[Event, T.Any, T.List[T.Any]]:  #669 (line in Coconut source)
    next_found = await parser  #670 (line in Coconut source)
    if (isinstance)(next_found, Just):  #671 (line in Coconut source)
        return _many_ignoring(parser, ignored, (next_found.x, found))  #672 (line in Coconut source)
    skipped = await ignored  #673 (line in Coconut source)
    if (isinstance)(skipped, Just):  #674 (line in Coconut source)
        return _many_ignoring(parser, ignored, found)  #675 (line in Coconut source)
    return pure(list(unfold(lambda cell: cell or None, found))[::-1])  #676 (line in Coconut source)



_coconut_typevar_O_8 = _coconut.typing.TypeVar("_coconut_typevar_O_8", infer_variance=True)  #679 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #679 (line in Coconut source)

@_coconut_tco  #685 (line in Coconut source)
def manySkipping(  #679 (line in Coconut source)
    parser: ConduitT[Event, _coconut_typevar_O_8, Maybe[_coconut_typevar_A_11]]  #680 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_8, T.List[_coconut_typevar_A_11]]:  #681 (line in Coconut source)
    """
    many' :: MonadThrow m => ConduitT Event o m (Maybe a) -> ConduitT Event o m [a]
    -- as many as there are, skipping everything else
    """  #685 (line in Coconut source)
    return _coconut_tail_call_of(manyIgnore)(parser, ignoreAnyTreeContent)  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manySkipping)  #679 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #689 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #689 (line in Coconut source)

@_coconut_tco  #693 (line in Coconut source)
def manyYield(parser: ConduitT[_coconut_typevar_I_0, _coconut_typevar_B_8, Maybe[_coconut_typevar_B_8]]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_B_8, Unit]:  #689 (line in Coconut source)
    """
    manyYield :: Monad m => ConduitT a b m (Maybe b) -> ConduitT a b m ()
    -- like many, but yields each as soon as it's there
    """  #693 (line in Coconut source)
    return _coconut_tail_call_of((bind))(parser, _coconut_lambda_partial(maybe, pure(()), lambda x: (seqM)(yield_(x), manyYield(parser))))  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyYield)  #689 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #697 (line in Coconut source)

@_coconut_tco  #703 (line in Coconut source)
def manyIgnoreYield(  #697 (line in Coconut source)
    parser: ConduitT[Event, _coconut_typevar_B_9, Maybe[_coconut_typevar_B_9]],  #698 (line in Coconut source)
    ignored: ConduitT[Event, _coconut_typevar_B_9, Maybe[T.Any]]  #699 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_B_9, Unit]:  #700 (line in Coconut source)
    """
    manyIgnoreYield :: MonadThrow m => ConduitT Event b m (Maybe b) -> ConduitT Event b m (Maybe ()) -> ConduitT Event b m ()
    """  #703 (line in Coconut source)
    return _coconut_tail_call_of((bind))(parser, _coconut_lambda_partial(maybe,  #704 (line in Coconut source)
        (bind)(ignored, _coconut_lambda_partial(maybe, pure(()), lambda _: manyIgnoreYield(parser, ignored))),  #705 (line in Coconut source)
        lambda x: (seqM)(yield_(x), manyIgnoreYield(parser, ignored))))  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyIgnoreYield)  #697 (line in Coconut source)


_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #710 (line in Coconut source)

@_coconut_tco  #715 (line in Coconut source)
def manyYieldSkipping(  #710 (line in Coconut source)
    parser: ConduitT[Event, _coconut_typevar_B_10, Maybe[_coconut_typevar_B_10]]  #711 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_B_10, Unit]:  #712 (line in Coconut source)
    """
    manyYield' :: MonadThrow m => ConduitT Event b m (Maybe b) -> ConduitT Event b m ()
    """  #715 (line in Coconut source)
    return _coconut_tail_call_of(manyIgnoreYield)(parser, ignoreAnyTreeContent)  #716 (line in Coconut source)


# Passing elements on, or skipping them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyYieldSkipping)  #710 (line in Coconut source)


@do  #722 (line in Coconut source)
@_coconut_lazy_annotated  #723 (line in Coconut source)
async def _take_content() -> ConduitT[Event, Event, Maybe[Unit]]:  #723 (line in Coconut source)
    _coconut_case_match_to_5 = await await_  #724 (line in Coconut source)
    if not TYPE_CHECKING:  #725 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_sentinel  #725 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #725 (line in Coconut source)
    if not TYPE_CHECKING:  #725 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #725 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #725 (line in Coconut source)
        if TYPE_CHECKING:  #725 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #725 (line in Coconut source)
            _coconut_match_set_name_event = _coconut.unmatched  #725 (line in Coconut source)
            event = _coconut.unmatched  #725 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #725 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #725 (line in Coconut source)
            if _coconut_match_temp_47 is not None:  #725 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_47[0]  #725 (line in Coconut source)
                _coconut_case_match_check_5 = True  #725 (line in Coconut source)
        if _coconut_case_match_check_5:  #725 (line in Coconut source)
            event = _coconut_match_set_name_event  #725 (line in Coconut source)
        if _coconut_case_match_check_5 and not ((isinstance)(event, (EventContent, EventCDATA))):  #725 (line in Coconut source)
            _coconut_case_match_check_5 = False  #725 (line in Coconut source)
            if not TYPE_CHECKING:  #725 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #725 (line in Coconut source)

    if _coconut_case_match_check_5 is True:  #725 (line in Coconut source)
        if TYPE_CHECKING:  #725 (line in Coconut source)
            assert (isinstance)(event, (EventContent, EventCDATA))  #725 (line in Coconut source)
        return (seqM)(yield_(event), pure(Just(())))  #726 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #727 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #727 (line in Coconut source)
            if TYPE_CHECKING:  #727 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #727 (line in Coconut source)
                _coconut_match_set_name_event = _coconut.unmatched  #727 (line in Coconut source)
                event = _coconut.unmatched  #727 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #727 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_47 is not _coconut_case_match_to_5 else _coconut_case_match_to_5  # type: _coconut_matched_fields  #727 (line in Coconut source)
                if _coconut_match_temp_48 is not None:  #727 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_48[0]  #727 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #727 (line in Coconut source)
            if _coconut_case_match_check_5:  #727 (line in Coconut source)
                event = _coconut_match_set_name_event  #727 (line in Coconut source)
            if _coconut_case_match_check_5 and not (_is_whitespace(event)):  #727 (line in Coconut source)
                _coconut_case_match_check_5 = False  #727 (line in Coconut source)
                if not TYPE_CHECKING:  #727 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #727 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #727 (line in Coconut source)
            if TYPE_CHECKING:  #727 (line in Coconut source)
                assert _is_whitespace(event)  #727 (line in Coconut source)
            return (seqM)(yield_(event), _take_content())  #728 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #729 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #729 (line in Coconut source)
            if TYPE_CHECKING:  #729 (line in Coconut source)
                event = _coconut_sentinel  #729 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #729 (line in Coconut source)
                _coconut_match_set_name_event = _coconut.unmatched  #729 (line in Coconut source)
                event = _coconut.unmatched  #729 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #729 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_47 is not _coconut_case_match_to_5 else _coconut_case_match_to_5  # type: _coconut_matched_fields  #729 (line in Coconut source)
                if _coconut_match_temp_49 is not None:  #729 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_49[0]  #729 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #729 (line in Coconut source)
            if _coconut_case_match_check_5:  #729 (line in Coconut source)
                event = _coconut_match_set_name_event  #729 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #729 (line in Coconut source)
            return (seqM)(leftover(event), pure(nothing))  #730 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #731 (line in Coconut source)
        if TYPE_CHECKING:  #731 (line in Coconut source)
            event = _coconut_sentinel  #731 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #731 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #731 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #731 (line in Coconut source)
            if _coconut_match_temp_50 is not None:  #731 (line in Coconut source)
                _coconut_case_match_check_5 = True  #731 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #731 (line in Coconut source)
            return pure(nothing)  #732 (line in Coconut source)


    #: takeContent :: MonadThrow m => ConduitT Event Event m (Maybe ())
    #: -- yields the next event if it's text
    if _coconut_case_match_check_5 is False:  #724 (line in Coconut source)
        if TYPE_CHECKING:  #724 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #724 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #724 (line in Coconut source)
                _coconut.match_already_handled()  #724 (line in Coconut source)
            else:  #724 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #724 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #724 (line in Coconut source)


takeContent: ConduitT[Event, Event, Maybe[Unit]] = _take_content()  #737 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #737 (line in Coconut source)


@do  #740 (line in Coconut source)
@_coconut_lazy_annotated  #741 (line in Coconut source)
async def takeTree(  #741 (line in Coconut source)
    matcher: _Matcher[T.Any],  #742 (line in Coconut source)
    parser: AttrParser[T.Any]  #743 (line in Coconut source)
    ) -> ConduitT[Event, Event, Maybe[Unit]]:  #744 (line in Coconut source)
    """
    takeTree :: MonadThrow m => NameMatcher a -> AttrParser b -> ConduitT Event Event m (Maybe ())
    -- yields all the events of an element, if it's one with this name and
    --  attributes that the parser can read (it needn't use all of them)
    """  #749 (line in Coconut source)
    _coconut_case_match_to_6 = await await_  #750 (line in Coconut source)
    if not TYPE_CHECKING:  #751 (line in Coconut source)
        _coconut_match_temp_51 = _coconut_sentinel  #751 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #751 (line in Coconut source)
    if not TYPE_CHECKING:  #751 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #751 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1:  #751 (line in Coconut source)
        if TYPE_CHECKING:  #751 (line in Coconut source)
            _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #751 (line in Coconut source)
            _coconut_match_set_name_event = _coconut.unmatched  #751 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #751 (line in Coconut source)
            _coconut_match_set_name_attributes = _coconut.unmatched  #751 (line in Coconut source)
            event = _coconut.unmatched  #751 (line in Coconut source)
            name = _coconut.unmatched  #751 (line in Coconut source)
            attributes = _coconut.unmatched  #751 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #751 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #751 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #751 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_51[0]  #751 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_temp_51[0]  #751 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, EventBeginElement if TYPE_CHECKING or _coconut_type(EventBeginElement) is _coconut_type else _coconut_checkable(EventBeginElement)):  #751 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #751 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #751 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_53[0]  #751 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_53[1]  #751 (line in Coconut source)
                        _coconut_case_match_check_6 = True  #751 (line in Coconut source)
        if _coconut_case_match_check_6:  #751 (line in Coconut source)
            event = _coconut_match_set_name_event  #751 (line in Coconut source)
            name = _coconut_match_set_name_name  #751 (line in Coconut source)
            attributes = _coconut_match_set_name_attributes  #751 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #751 (line in Coconut source)
        if TYPE_CHECKING:  #751 (line in Coconut source)
            assert _coconut.isinstance(event, EventBeginElement)  #751 (line in Coconut source)
        matches = (isinstance)(_matcher(matcher).runNameMatcher(name), Just)  #752 (line in Coconut source)
        if matches and (isinstance)(parser.runAttrParser(attributes), Right):  #753 (line in Coconut source)
            return (seqM)(yield_(event), _take_inside((name, ())))  #754 (line in Coconut source)
        return (seqM)(leftover(event), pure(nothing))  #755 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #756 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #756 (line in Coconut source)
            if TYPE_CHECKING:  #756 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #756 (line in Coconut source)
                _coconut_match_set_name_event = _coconut.unmatched  #756 (line in Coconut source)
                event = _coconut.unmatched  #756 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #756 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_51 is not _coconut_case_match_to_6 else _coconut_case_match_to_6  # type: _coconut_matched_fields  #756 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #756 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_54[0]  #756 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #756 (line in Coconut source)
            if _coconut_case_match_check_6:  #756 (line in Coconut source)
                event = _coconut_match_set_name_event  #756 (line in Coconut source)
            if _coconut_case_match_check_6 and not (_is_whitespace(event)):  #756 (line in Coconut source)
                _coconut_case_match_check_6 = False  #756 (line in Coconut source)
                if not TYPE_CHECKING:  #756 (line in Coconut source)
                    _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #756 (line in Coconut source)

        if _coconut_case_match_check_6 is True:  #756 (line in Coconut source)
            if TYPE_CHECKING:  #756 (line in Coconut source)
                assert _is_whitespace(event)  #756 (line in Coconut source)
            return (seqM)(yield_(event), takeTree(matcher, parser))  #757 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #758 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #758 (line in Coconut source)
            if TYPE_CHECKING:  #758 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #758 (line in Coconut source)
                _coconut_match_set_name_event = _coconut.unmatched  #758 (line in Coconut source)
                event = _coconut.unmatched  #758 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #758 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_51 is not _coconut_case_match_to_6 else _coconut_case_match_to_6  # type: _coconut_matched_fields  #758 (line in Coconut source)
                if _coconut_match_temp_55 is not None:  #758 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_55[0]  #758 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #758 (line in Coconut source)
            if _coconut_case_match_check_6:  #758 (line in Coconut source)
                event = _coconut_match_set_name_event  #758 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #758 (line in Coconut source)
            return (seqM)(leftover(event), pure(nothing))  #759 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #760 (line in Coconut source)
        if TYPE_CHECKING:  #760 (line in Coconut source)
            event = _coconut_sentinel  #760 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #760 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #760 (line in Coconut source)
            _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #760 (line in Coconut source)
            if _coconut_match_temp_56 is not None:  #760 (line in Coconut source)
                _coconut_case_match_check_6 = True  #760 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #760 (line in Coconut source)
            return pure(nothing)  #761 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #750 (line in Coconut source)
        if TYPE_CHECKING:  #750 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #750 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #750 (line in Coconut source)
                _coconut.match_already_handled()  #750 (line in Coconut source)
            else:  #750 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #750 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #750 (line in Coconut source)


@do  #764 (line in Coconut source)
@_coconut_lazy_annotated  #765 (line in Coconut source)
async def _take_inside(open: T.Any) -> ConduitT[Event, Event, Maybe[Unit]]:  #765 (line in Coconut source)
    """Yields what's left of an element, given the names of it and those inside of it that are open."""  #766 (line in Coconut source)
    if not open:  #767 (line in Coconut source)
        return pure(Just(()))  #768 (line in Coconut source)
    event = await await_  #769 (line in Coconut source)
    name, outer = open  #770 (line in Coconut source)
    _coconut_case_match_to_7 = event  #771 (line in Coconut source)
    if not TYPE_CHECKING:  #772 (line in Coconut source)
        _coconut_match_temp_57 = _coconut_sentinel  #772 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #772 (line in Coconut source)
    if TYPE_CHECKING:  #772 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #772 (line in Coconut source)
        _coconut_match_set_name_ended = _coconut.unmatched  #772 (line in Coconut source)
        ended = _coconut.unmatched  #772 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #772 (line in Coconut source)
        _coconut_match_temp_57 = _coconut_match_fields(_coconut_case_match_to_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #772 (line in Coconut source)
        if _coconut_match_temp_57 is not None:  #772 (line in Coconut source)
            _coconut_match_temp_58 = _coconut_match_temp_57[0]  #772 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_58, EventEndElement if TYPE_CHECKING or _coconut_type(EventEndElement) is _coconut_type else _coconut_checkable(EventEndElement)):  #772 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #772 (line in Coconut source)
                if _coconut_match_temp_59 is not None:  #772 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_59[0]  #772 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #772 (line in Coconut source)
    if _coconut_case_match_check_7:  #772 (line in Coconut source)
        ended = _coconut_match_set_name_ended  #772 (line in Coconut source)
    if _coconut_case_match_check_7 and not (ended != name):  #772 (line in Coconut source)
        _coconut_case_match_check_7 = False  #772 (line in Coconut source)

    if _coconut_case_match_check_7 is True:  #772 (line in Coconut source)
        if TYPE_CHECKING:  #772 (line in Coconut source)
            assert _coconut.isinstance(event, Just)  #772 (line in Coconut source)
            assert ended != name  #772 (line in Coconut source)
        return throwM(InvalidEndElement(name, event))  #773 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #774 (line in Coconut source)
        if TYPE_CHECKING:  #774 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #774 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #774 (line in Coconut source)
            found = _coconut.unmatched  #774 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_57 is _coconut_case_match_to_7 or _coconut.isinstance(_coconut_case_match_to_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #774 (line in Coconut source)
            _coconut_match_temp_60 = _coconut_match_fields(_coconut_case_match_to_7, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_57 is not _coconut_case_match_to_7 else _coconut_case_match_to_7  # type: _coconut_matched_fields  #774 (line in Coconut source)
            if _coconut_match_temp_60 is not None:  #774 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_60[0]  #774 (line in Coconut source)
                _coconut_case_match_check_7 = True  #774 (line in Coconut source)
        if _coconut_case_match_check_7:  #774 (line in Coconut source)
            found = _coconut_match_set_name_found  #774 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #774 (line in Coconut source)
            await yield_(found)  #775 (line in Coconut source)
            return _take_inside(  #776 (line in Coconut source)
                (found.name, open) if (isinstance)(found, EventBeginElement)  #777 (line in Coconut source)
                else outer if (isinstance)(found, EventEndElement)  #778 (line in Coconut source)
                else open)  #779 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #781 (line in Coconut source)
        if TYPE_CHECKING:  #781 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #781 (line in Coconut source)
            assert not _coconut.isinstance(event, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #781 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #781 (line in Coconut source)
            _coconut_match_temp_61 = _coconut_match_fields(_coconut_case_match_to_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #781 (line in Coconut source)
            if _coconut_match_temp_61 is not None:  #781 (line in Coconut source)
                _coconut_case_match_check_7 = True  #781 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #781 (line in Coconut source)
            if TYPE_CHECKING:  #781 (line in Coconut source)
                assert _coconut.isinstance(event, Nothing)  #781 (line in Coconut source)
            return throwM(InvalidEndElement(name, event))  #782 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #771 (line in Coconut source)
        if TYPE_CHECKING:  #771 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #771 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #771 (line in Coconut source)
                _coconut.match_already_handled()  #771 (line in Coconut source)
            else:  #771 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #771 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #771 (line in Coconut source)
            assert not _coconut.isinstance(event, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #771 (line in Coconut source)


@_coconut_tco  #785 (line in Coconut source)
def takeTreeContent(  #785 (line in Coconut source)
    matcher: _Matcher[T.Any],  #786 (line in Coconut source)
    parser: AttrParser[T.Any]  #787 (line in Coconut source)
    ) -> ConduitT[Event, Event, Maybe[Unit]]:  #788 (line in Coconut source)
    """
    takeTreeContent :: MonadThrow m => NameMatcher a -> AttrParser b -> ConduitT Event Event m (Maybe ())
    -- the same, or text
    """  #792 (line in Coconut source)
    return _coconut_tail_call_of(orE)(takeTree(matcher, parser), takeContent)  #793 (line in Coconut source)


#: takeAnyTreeContent :: MonadThrow m => ConduitT Event Event m (Maybe ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeTreeContent)  #785 (line in Coconut source)


takeAnyTreeContent: ConduitT[Event, Event, Maybe[Unit]] = takeTreeContent(  #797 (line in Coconut source)
    anyName, ignoreAttrs)  #798 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #797 (line in Coconut source)


@_coconut_tco  #802 (line in Coconut source)
def _ignored(  #802 (line in Coconut source)
    p: ConduitT[Event, Event, Maybe[Unit]]  #803 (line in Coconut source)
    ) -> ConduitT[Event, T.Any, Maybe[Unit]]:  #804 (line in Coconut source)
    return _coconut_tail_call_of(fuseUpstream)(p, _C.sinkNull)  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignored)  #802 (line in Coconut source)


@_coconut_tco  #807 (line in Coconut source)
def ignoreTree(  #807 (line in Coconut source)
    matcher: _Matcher[T.Any],  #808 (line in Coconut source)
    parser: AttrParser[T.Any]  #809 (line in Coconut source)
    ) -> ConduitT[Event, T.Any, Maybe[Unit]]:  #810 (line in Coconut source)
    """
    ignoreTree :: MonadThrow m => NameMatcher a -> AttrParser b -> ConduitT Event o m (Maybe ())
    -- skips an element and everything in it
    """  #814 (line in Coconut source)
    return _coconut_tail_call_of(_ignored)(takeTree(matcher, parser))  #815 (line in Coconut source)


#: ignoreContent :: MonadThrow m => ConduitT Event o m (Maybe ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreTree)  #807 (line in Coconut source)


ignoreContent: ConduitT[Event, T.Any, Maybe[Unit]] = _ignored(takeContent)  #819 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #819 (line in Coconut source)


@_coconut_tco  #822 (line in Coconut source)
def ignoreTreeContent(  #822 (line in Coconut source)
    matcher: _Matcher[T.Any],  #823 (line in Coconut source)
    parser: AttrParser[T.Any]  #824 (line in Coconut source)
    ) -> ConduitT[Event, T.Any, Maybe[Unit]]:  #825 (line in Coconut source)
    """
    ignoreTreeContent :: MonadThrow m => NameMatcher a -> AttrParser b -> ConduitT Event o m (Maybe ())
    """  #828 (line in Coconut source)
    return _coconut_tail_call_of(_ignored)(takeTreeContent(matcher, parser))  #829 (line in Coconut source)


#: ignoreAnyTreeContent :: MonadThrow m => ConduitT Event o m (Maybe ())
#: -- skips the next element or text, whatever it is
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreTreeContent)  #822 (line in Coconut source)


ignoreAnyTreeContent: ConduitT[Event, T.Any, Maybe[Unit]] = _ignored(takeAnyTreeContent)  #834 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #834 (line in Coconut source)


__all__ = [  #837 (line in Coconut source)
    "ParseSettings",  #838 (line in Coconut source)
    "DecodeEntities",  #839 (line in Coconut source)
    "DecodeIllegalCharacters",  #840 (line in Coconut source)
    "PositionRange",  #841 (line in Coconut source)
    "decodeXmlEntities",  #842 (line in Coconut source)
    "decodeHtmlEntities",  #843 (line in Coconut source)
    "detectUtf",  #844 (line in Coconut source)
    "parseBytes",  #845 (line in Coconut source)
    "parseBytesPos",  #846 (line in Coconut source)
    "parseText",  #847 (line in Coconut source)
    "parseTextPos",  #848 (line in Coconut source)
    "parseFile",  #849 (line in Coconut source)
    "parseLBS",  #850 (line in Coconut source)
    "XmlException",  #851 (line in Coconut source)
    "InvalidEndElement",  #852 (line in Coconut source)
    "InvalidEntity",  #853 (line in Coconut source)
    "MissingAttribute",  #854 (line in Coconut source)
    "UnparsedAttributes",  #855 (line in Coconut source)
    "NameMatcher",  #856 (line in Coconut source)
    "matching",  #857 (line in Coconut source)
    "anyName",  #858 (line in Coconut source)
    "anyOf",  #859 (line in Coconut source)
    "AttrParser",  #860 (line in Coconut source)
    "optionalAttrRaw",  #861 (line in Coconut source)
    "requireAttrRaw",  #862 (line in Coconut source)
    "attr",  #863 (line in Coconut source)
    "optionalAttr",  #864 (line in Coconut source)
    "requireAttr",  #865 (line in Coconut source)
    "ignoreAttrs",  #866 (line in Coconut source)
    "tag_",  #867 (line in Coconut source)
    "tagNoAttr",  #868 (line in Coconut source)
    "tagIgnoreAttrs",  #869 (line in Coconut source)
    "ignoreEmptyTag",  #870 (line in Coconut source)
    "contentMaybe",  #871 (line in Coconut source)
    "content",  #872 (line in Coconut source)
    "choose",  #873 (line in Coconut source)
    "force",  #874 (line in Coconut source)
    "many",  #875 (line in Coconut source)
    "many_",  #876 (line in Coconut source)
    "manyIgnore",  #877 (line in Coconut source)
    "manySkipping",  #878 (line in Coconut source)
    "manyYield",  #879 (line in Coconut source)
    "manyIgnoreYield",  #880 (line in Coconut source)
    "manyYieldSkipping",  #881 (line in Coconut source)
    "takeContent",  #882 (line in Coconut source)
    "takeTreeContent",  #883 (line in Coconut source)
    "takeAnyTreeContent",  #884 (line in Coconut source)
    "ignoreTree",  #885 (line in Coconut source)
    "ignoreContent",  #886 (line in Coconut source)
    "ignoreTreeContent",  #887 (line in Coconut source)
    "ignoreAnyTreeContent",  #888 (line in Coconut source)
    "EventPos",  #889 (line in Coconut source)
    "tag",  #890 (line in Coconut source)
    "orE",  #891 (line in Coconut source)
    "takeTree"]  #892 (line in Coconut source)
