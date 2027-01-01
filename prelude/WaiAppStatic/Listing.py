#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a03f8df

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/WaiAppStatic/Listing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
WaiAppStatic.Listing (the wai-app-static package): a page of what's in a folder.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import urllib.parse as _parse  #6 (line in Coconut source)

from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Data.Time import defaultTimeLocale  #12 (line in Coconut source)
from prelude.Data.Time import formatTime  #12 (line in Coconut source)
from prelude.Data.Time import posixSecondsToUTCTime  #12 (line in Coconut source)
from prelude.Lucid import Html  #13 (line in Coconut source)
from prelude.Lucid import a_  #13 (line in Coconut source)
from prelude.Lucid import alt_  #13 (line in Coconut source)
from prelude.Lucid import body_  #13 (line in Coconut source)
from prelude.Lucid import charset_  #13 (line in Coconut source)
from prelude.Lucid import class_  #13 (line in Coconut source)
from prelude.Lucid import doctypehtml_  #13 (line in Coconut source)
from prelude.Lucid import h1_  #13 (line in Coconut source)
from prelude.Lucid import head_  #13 (line in Coconut source)
from prelude.Lucid import href_  #13 (line in Coconut source)
from prelude.Lucid import img_  #13 (line in Coconut source)
from prelude.Lucid import meta_  #13 (line in Coconut source)
from prelude.Lucid import renderBS  #13 (line in Coconut source)
from prelude.Lucid import src_  #13 (line in Coconut source)
from prelude.Lucid import style_  #13 (line in Coconut source)
from prelude.Lucid import table_  #13 (line in Coconut source)
from prelude.Lucid import tbody_  #13 (line in Coconut source)
from prelude.Lucid import td_  #13 (line in Coconut source)
from prelude.Lucid import th_  #13 (line in Coconut source)
from prelude.Lucid import thead_  #13 (line in Coconut source)
from prelude.Lucid import title_  #13 (line in Coconut source)
from prelude.Lucid import toHtml  #13 (line in Coconut source)
from prelude.Lucid import tr_  #13 (line in Coconut source)
from prelude.WaiAppStatic.Types import File  #38 (line in Coconut source)
from prelude.WaiAppStatic.Types import Folder  #38 (line in Coconut source)
from prelude.WaiAppStatic.Types import Piece  #38 (line in Coconut source)
from prelude.WaiAppStatic.Types import Pieces  #38 (line in Coconut source)

_STYLE = """
table { margin: 0 auto; width: 760px; border-collapse: collapse; font-family: sans-serif; }
table, th, td { border: 1px solid #353948; }
td.size { text-align: right; font-size: 0.7em; width: 50px }
td.date { text-align: right; font-size: 0.7em; width: 130px }
td { padding-right: 1em; padding-left: 1em; }
th.first { background-color: white; width: 24px }
td.first { padding-right: 0; padding-left: 0; text-align: center }
tr { background-color: white; }
tr.alt { background-color: #A3B5BA }
th { background-color: #3C4569; color: white; font-size: 1.125em; }
h1 { width: 760px; margin: 1em auto; font-size: 1em; font-family: sans-serif }
img { width: 20px }
a { text-decoration: none }
"""  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def defaultListing(pieces: Pieces, folder: Folder) -> IO[bytes]:  #57 (line in Coconut source)
    """
    defaultListing :: Listing
    -- a table of the folder's folders and files, with links to them, and to the
    --  folders that it's in
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (renderBS)(_page([piece.name for piece in pieces], folder)))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultListing)  #57 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _page(names: _coconut.typing.Sequence[str], folder: Folder) -> Html[T.Any]:  #66 (line in Coconut source)
    path = [name for name in names if name]  #67 (line in Coconut source)
    has_slash = not names or not names[-1]  #68 (line in Coconut source)
    icon = lambda name: "../" * (len(names) - 1) + f".hidden/{name}.png"  #69 (line in Coconut source)
    parents: _coconut.typing.Sequence[Either[Piece, File]] = [Left(Piece("..")),] if path else []  #70 (line in Coconut source)
    rows = [*parents, *sorted(folder.folderContents, key=_sort_key)]  #71 (line in Coconut source)
    # (relative to a path with no slash at its end, a name is next to the folder, rather than in it)
    within = "" if has_slash else _quoted(names[-1]) + "/"  #73 (line in Coconut source)
    return _coconut_tail_call_of(doctypehtml_)(  #74 (line in Coconut source)
        head_(  #75 (line in Coconut source)
            meta_([charset_("utf-8"),]),  #76 (line in Coconut source)
            title_("/".join(names) or "root folder"),  #77 (line in Coconut source)
            style_(_STYLE)),  #78 (line in Coconut source)
        body_(  #80 (line in Coconut source)
            h1_(_breadcrumbs(["root", *path], has_slash)),  #81 (line in Coconut source)
            table_(  #82 (line in Coconut source)
                thead_(  #83 (line in Coconut source)
                    tr_(  #84 (line in Coconut source)
                        th_([class_("first"),], img_([src_(icon("haskell")), alt_("")])),  #85 (line in Coconut source)
                        *map(th_, ["Name", "Modified", "Size"]))),  #86 (line in Coconut source)
                tbody_(mapM_(_coconut_partial(_row, within, icon("folder")), enumerate(rows))))))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_page)  #66 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _quoted(name: str) -> str:  #95 (line in Coconut source)
    return _coconut_tail_call_of(_parse.quote)(name, safe="")  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #95 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    def _sort_key(entry: Either[Piece, File]) -> (_coconut.typing.Tuple[int, str]):  #98 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #98 (line in Coconut source)
            if _coconut.isinstance(entry, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(entry, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #98 (line in Coconut source)
                pass  #98 (line in Coconut source)
            else:  #98 (line in Coconut source)
                _coconut.match_must_be_total(entry)  #98 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        if _coconut.isinstance(entry, Left):  #100 (line in Coconut source)
            folder = _coconut.data_fields_tuple(_coconut.fields_of(Left)(entry))[0]  #100 (line in Coconut source)
            return (0, folder.name)  #100 (line in Coconut source)
        if _coconut.isinstance(entry, Right):  #101 (line in Coconut source)
            file = _coconut.data_fields_tuple(_coconut.fields_of(Right)(entry))[0]  #101 (line in Coconut source)
            return (1, file.fileName.name)  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    @_coconut_match_params('1 entry', {"entry": 'Either[Piece, File]', "return": '(_coconut.typing.Tuple[int, str])'})  #98 (line in Coconut source)
    def _sort_key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #100 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_folder = _coconut_match_temp_1[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #100 (line in Coconut source)
                        _coconut_match_check_0 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                folder = _coconut_match_set_name_folder  #100 (line in Coconut source)

                return (0, folder.name)  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #101 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_3[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #101 (line in Coconut source)
                        _coconut_match_check_0 = None  #101 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                file = _coconut_match_set_name_file  #101 (line in Coconut source)

                return (1, file.fileName.name)  #101 (line in Coconut source)



        if not _coconut_match_check_0:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sort_key', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #98 (line in Coconut source)




@_coconut_tco  #104 (line in Coconut source)
def _breadcrumbs(names: _coconut.typing.Sequence[str], has_slash: bool) -> Html[T.Any]:  #104 (line in Coconut source)
    """Links to all of the folders on the way, but for the one that's shown."""  #105 (line in Coconut source)
    *above, here = names  #106 (line in Coconut source)

    @_coconut_tco  #108 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #108 (line in Coconut source)
    def link(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #108 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #108 (line in Coconut source)
            i = _coconut_sentinel  #108 (line in Coconut source)
            name = _coconut_sentinel  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('def link((i, name))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_args[0]  #108 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('def link((i, name))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_4[0]  #108 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_match_temp_4[1]  #108 (line in Coconut source)
        if _coconut_match_kwargs:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('def link((i, name))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
        i = _coconut_match_set_name_i  #108 (line in Coconut source)
        name = _coconut_match_set_name_name  #108 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #108 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def link((i, name))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

        return _coconut_tail_call_of((mappend))(  #110 (line in Coconut source)
            a_([href_("../" * (len(above) - i - (0 if has_slash else 1)) or "."),], name),  #109 (line in Coconut source)
            toHtml(" / "))  #110 (line in Coconut source)

    if TYPE_CHECKING:  #108 (line in Coconut source)
        @_coconut_match_signature(link)  # type: ignore  #108 (line in Coconut source)
        def link(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #108 (line in Coconut source)


    return _coconut_tail_call_of((seqM))(mapM_(link, enumerate(above)), toHtml(here))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_breadcrumbs)  #104 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _row(within: str, icon: str, numbered: (_coconut.typing.Tuple[int, Either[Piece, File]])) -> Html[T.Any]:  #116 (line in Coconut source)
    i, entry = numbered  #117 (line in Coconut source)
    name, picture, modified, size = _cells(icon, entry)  #118 (line in Coconut source)
    return _coconut_tail_call_of(tr_)(  #119 (line in Coconut source)
        [class_("alt"),] if i % 2 else [],  #120 (line in Coconut source)
        td_([class_("first"),], picture),  #121 (line in Coconut source)
        td_(a_([href_(within + (name if name == ".." else _quoted(name))),], name)),  #122 (line in Coconut source)
        td_([class_("date"),], modified),  #123 (line in Coconut source)
        td_([class_("size"),], size))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #116 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    def _cells(icon: str, entry: Either[Piece, File]) -> (_coconut.typing.Tuple[str, T.Any, str, str]):  #128 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #128 (line in Coconut source)
            if _coconut.isinstance(entry, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(entry, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #128 (line in Coconut source)
                pass  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                _coconut.match_must_be_total(entry)  #128 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut.isinstance(entry, Left):  #130 (line in Coconut source)
            folder = _coconut.data_fields_tuple(_coconut.fields_of(Left)(entry))[0]  #130 (line in Coconut source)
            return (folder.name, img_([src_(icon), alt_("Folder")]), "", "")  #131 (line in Coconut source)
        if _coconut.isinstance(entry, Right):  #133 (line in Coconut source)
            file = _coconut.data_fields_tuple(_coconut.fields_of(Right)(entry))[0]  #133 (line in Coconut source)
            return (file.fileName.name,  #134 (line in Coconut source)
                "",  #135 (line in Coconut source)
                _shown_time(file.fileGetModified),  #136 (line in Coconut source)
                _shown_size(file.fileGetSize))  #137 (line in Coconut source)


        raise _coconut.NotImplementedError  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    @_coconut_match_params('2 icon, entry', {"icon": 'str', "entry": 'Either[Piece, File]', "return": '(_coconut.typing.Tuple[str, T.Any, str, str])'})  #128 (line in Coconut source)
    def _cells(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        if not _coconut_match_check_1:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("icon" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                _coconut_match_set_name_icon = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #130 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_folder = _coconut_match_temp_6[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_1 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #130 (line in Coconut source)
                        _coconut_match_check_1 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, Left, 'Left', 1, ())  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                icon = _coconut_match_set_name_icon  #130 (line in Coconut source)
                folder = _coconut_match_set_name_folder  #130 (line in Coconut source)

                return (folder.name, img_([src_(icon), alt_("Folder")]), "", "")  #131 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            if _coconut_match_args_len == 2:  #133 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #133 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_8[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_1 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #133 (line in Coconut source)
                        _coconut_match_check_1 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Right, 'Right', 1, ())  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                file = _coconut_match_set_name_file  #133 (line in Coconut source)

                return (file.fileName.name,  #134 (line in Coconut source)
                    "",  #135 (line in Coconut source)
                    _shown_time(file.fileGetModified),  #136 (line in Coconut source)
                    _shown_size(file.fileGetSize))  #137 (line in Coconut source)



        if not _coconut_match_check_1:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cells', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #128 (line in Coconut source)




if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def _shown_time(modified: T.Any) -> str:  #141 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        if _coconut.isinstance(modified, Just):  #143 (line in Coconut source)
            seconds = _coconut.data_fields_tuple(_coconut.fields_of(Just)(modified))[0]  #143 (line in Coconut source)
            return formatTime(  #143 (line in Coconut source)
                defaultTimeLocale, "%d-%b-%Y %X", posixSecondsToUTCTime(seconds))  #144 (line in Coconut source)
        return ""  #146 (line in Coconut source)


else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_match_params('1 modified', {"modified": 'T.Any', "return": 'str'})  #141 (line in Coconut source)
    def _shown_time(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        if not _coconut_match_check_2:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #143 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #143 (line in Coconut source)
                        _coconut_match_set_name_seconds = _coconut_match_temp_10[0]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_2 = True  #143 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #143 (line in Coconut source)
                        _coconut_match_check_2 = None  #143 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #143 (line in Coconut source)

                return _coconut_tail_call_of(formatTime)(  #143 (line in Coconut source)
                    defaultTimeLocale, "%d-%b-%Y %X", posixSecondsToUTCTime(seconds))  #144 (line in Coconut source)

        if not _coconut_match_check_2:  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)

                return ""  #146 (line in Coconut source)



        if not _coconut_match_check_2:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_time', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #141 (line in Coconut source)




if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def _shown_size(size: int, unit: str=_coconut.typing.cast(_coconut.typing.Any, ...)) -> str:  #149 (line in Coconut source)

        if size > 1024 and unit != "GB":  #151 (line in Coconut source)
            return _shown_size(  #151 (line in Coconut source)
                size // 1024, _UNITS[_UNITS.index(unit) + 1])  #152 (line in Coconut source)
        return f"{size:,} {unit}"  #154 (line in Coconut source)


else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 size, unit="B"', {"size": 'int', "unit": 'str', "return": 'str'})  #149 (line in Coconut source)
    def _shown_size(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #149 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #149 (line in Coconut source)
        while True:  #149 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #149 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
            if not _coconut_match_check_3:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("size" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "unit" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("size")  #151 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("unit") if "unit" in _coconut_match_kwargs else _coconut_sentinel  #151 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_11  #151 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_12 is _coconut_sentinel:  #151 (line in Coconut source)
                        _coconut_match_temp_12 = "B"  #151 (line in Coconut source)
                    _coconut_match_set_name_unit = _coconut_match_temp_12  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_3 = True  #151 (line in Coconut source)
                if _coconut_match_check_3:  #151 (line in Coconut source)
                    size = _coconut_match_set_name_size  #151 (line in Coconut source)
                    unit = _coconut_match_set_name_unit  #151 (line in Coconut source)
                    if size > 1024 and unit != "GB":  #151 (line in Coconut source)

                        try:  #151 (line in Coconut source)
                            _coconut_tre_check_0 = _shown_size is _coconut_recursive_func_0  #151 (line in Coconut source)
                        except _coconut.NameError:  #151 (line in Coconut source)
                            _coconut_tre_check_0 = False  #151 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #151 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #151 (line in Coconut source)
                                size // 1024, _UNITS[_UNITS.index(unit) + 1])  #152 (line in Coconut source)
                            continue  #151 (line in Coconut source)
                        else:  #151 (line in Coconut source)
                            return _coconut_tail_call_of(_shown_size)(  #151 (line in Coconut source)
                                size // 1024, _UNITS[_UNITS.index(unit) + 1])  #152 (line in Coconut source)

                    else:  #151 (line in Coconut source)
                        _coconut_match_check_3 = False  #151 (line in Coconut source)

            if not _coconut_match_check_3:  #154 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("size" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "unit" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("size")  #154 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("unit") if "unit" in _coconut_match_kwargs else _coconut_sentinel  #154 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_13  #154 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_14 is _coconut_sentinel:  #154 (line in Coconut source)
                        _coconut_match_temp_14 = "B"  #154 (line in Coconut source)
                    _coconut_match_set_name_unit = _coconut_match_temp_14  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_3 = True  #154 (line in Coconut source)
                if _coconut_match_check_3:  #154 (line in Coconut source)
                    size = _coconut_match_set_name_size  #154 (line in Coconut source)
                    unit = _coconut_match_set_name_unit  #154 (line in Coconut source)

                    return f"{size:,} {unit}"  #154 (line in Coconut source)



            if _coconut_match_check_3 is False:  #149 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _shown_size', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)
            return None  #149 (line in Coconut source)

    _coconut_recursive_func_0 = _shown_size  #149 (line in Coconut source)



_UNITS = ("B", "KB", "MB", "GB")  #157 (line in Coconut source)


__all__ = ["defaultListing",]  #160 (line in Coconut source)
